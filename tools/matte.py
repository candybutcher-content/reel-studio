import json
import sys
from pathlib import Path

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks.python import BaseOptions
from mediapipe.tasks.python.vision import ImageSegmenter, ImageSegmenterOptions, RunningMode
from PIL import Image

ROOT = Path(__file__).resolve().parents[1] / "engine"


def remove_bag(rgb, alpha):
    n, lab, st, _ = cv2.connectedComponentsWithStats((alpha > 60).astype(np.uint8))
    if n > 2:
        for i in range(1, n):
            if st[i, 4] < st[1:, 4].max() * 0.02:
                alpha[lab == i] = 0
    return cv2.GaussianBlur(alpha, (3, 3), 0)


def guided(guide, p, r, eps):
    k = (2 * r + 1, 2 * r + 1)
    mg, mp_ = cv2.blur(guide, k), cv2.blur(p, k)
    cov = cv2.blur(guide * p, k) - mg * mp_
    var = cv2.blur(guide * guide, k) - mg * mg
    a = cov / (var + eps)
    b = mp_ - a * mg
    return cv2.blur(a, k) * guide + cv2.blur(b, k)


model, video, timeline = sys.argv[1:4]
limit = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
starts = set(json.loads(Path(timeline).read_text(encoding="utf-8"))["cutStarts"])
out = ROOT / "public" / "person"
out.mkdir(parents=True, exist_ok=True)
opts = ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path=model),
    running_mode=RunningMode.VIDEO,
    output_confidence_masks=True,
    output_category_mask=False,
)
cap = cv2.VideoCapture(video)
i, prev = 0, None
with ImageSegmenter.create_from_options(opts) as seg:
    while i < limit:
        ok, fr = cap.read()
        if not ok:
            break
        small = cv2.resize(fr, (540, 960), interpolation=cv2.INTER_AREA)
        rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
        img = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        bg = seg.segment_for_video(img, int(i * 1000 / 30)).confidence_masks[0].numpy_view()
        p = 1 - bg.squeeze().astype(np.float32)
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
        p = np.clip((guided(gray, p, 6, 1e-3) - 0.42) / 0.3, 0, 1)
        if i in starts or prev is None:
            prev = p
        prev = 0.88 * p + 0.12 * prev
        a = cv2.resize(prev, (1080, 1920), interpolation=cv2.INTER_CUBIC).clip(0, 1)
        rgb_full = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
        rgba = np.dstack([rgb_full, remove_bag(rgb_full, (a * 255).astype(np.uint8))])
        Image.fromarray(rgba, "RGBA").save(out / f"{i:05d}.webp", quality=93, method=2, alpha_quality=95)
        i += 1
print("wrote", i)
