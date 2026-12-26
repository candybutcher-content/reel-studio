import hashlib
import importlib.util
import subprocess
import urllib.request

import numpy as np

from .project import FPS, H, ROOT, W, load, save

STEP = 3
MODELS = {
    "face": ("face_detector/blaze_face_short_range/float16", "b4578f35940bf5a1a655214a1cce5cab13eba73c1297cd78e1a04c2380b0152f"),
    "person": ("image_segmenter/selfie_multiclass_256x256/float32", "c6748b1253a99067ef71f7e26ca71096cd449baefa8f101900ea23016507e0e0"),
}


def model(name):
    where, sha = MODELS[name]
    path = ROOT / "models" / f"{where.split('/')[1]}.tflite"
    if not path.exists():
        data = urllib.request.urlopen(f"https://storage.googleapis.com/mediapipe-models/{where}/latest/{path.name}", timeout=60).read()
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(data)
    if hashlib.sha256(path.read_bytes()).hexdigest() != sha:
        path.unlink()
        raise SystemExit(f"{path.name} is not the expected model file")
    return str(path)


def track(project):
    out, source = project / "media" / "face.json", load(project / "media" / "source.json")
    old = load(out) or {}
    if source.get("plan") or old.get("id") == source["id"] and all(len(b) == 5 for b in old["boxes"]):
        return
    if not importlib.util.find_spec("mediapipe"):
        return print("face tracking skipped: it needs `uv run --group matte`")
    import mediapipe as mp
    from mediapipe.tasks.python import BaseOptions, vision

    w, h = 540, 960
    read = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(project / "media" / "source.mp4"), "-vf", rf"select=not(mod(n\,{STEP})),scale={w}:{h}",
                             "-fps_mode", "vfr", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    found = []
    options = vision.FaceDetectorOptions(base_options=BaseOptions(model_asset_path=model("face")), running_mode=vision.RunningMode.VIDEO)
    cutter = vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=model("person")), output_confidence_masks=True)
    with vision.FaceDetector.create_from_options(options) as detector, vision.ImageSegmenter.create_from_options(cutter) as segmenter:
        while len(data := read.stdout.read(w * h * 3)) == w * h * 3:
            image = mp.Image(image_format=mp.ImageFormat.SRGB, data=np.frombuffer(data, np.uint8).reshape(h, w, 3).copy())
            boxes = [d.bounding_box for d in detector.detect_for_video(image, len(found) * STEP * 1000 // FPS).detections]
            b = max(boxes, key=lambda b: b.width * b.height, default=None)
            if not b:
                found.append(None)
                continue
            # Top of the hair: the first row above the face where the person is clearly wider than a stray pixel.
            room = segmenter.segment(image).confidence_masks[0].numpy_view().squeeze()
            above = room[: max(1, b.origin_y + b.height // 2), max(0, b.origin_x) : b.origin_x + b.width]
            rows = np.flatnonzero((above < 0.5).sum(1) > b.width * 0.15)
            hair = rows[0] if len(rows) else b.origin_y
            found.append([b.origin_x * W / w, b.origin_y * H / h, b.width * W / w, b.height * H / h, hair * H / h])
    if read.wait():
        raise SystemExit("could not read the footage for face tracking")
    save(out, {"id": source["id"], "boxes": fill(found)})
    print(f"face found in {sum(b is not None for b in found)} of {len(found)} samples")


def fill(found):
    at = [i for i, b in enumerate(found) if b]
    if not at:
        return []
    known = np.array([found[i] for i in at], float)
    full = np.stack([np.interp(range(len(found)), at, known[:, k]) for k in range(known.shape[1])], 1)
    pad = np.pad(full, ((1, 1), (0, 0)), "edge")
    return np.round(pad[:-2] / 4 + pad[1:-1] / 2 + pad[2:] / 4).astype(int).tolist()


def framing(beat, boxes, caption):
    """Where to put the footage so that the chin stays above the captions. Returns the shot and the face boxes of the beat."""
    if not boxes:
        return None, []
    faces = [boxes[min((c["src"] + i) // STEP, len(boxes) - 1)] for c in beat["clips"] for i in range(-c["from"] % STEP, c["frames"], STEP)]
    if not faces:
        return None, []
    a = np.array(faces, float)
    x, chin, tall = np.median(a[:, 0] + a[:, 2] / 2), np.percentile(a[:, 1] + a[:, 3], 90), np.median(a[:, 3])
    hair = np.median(a[:, 4])
    faces = [f[:4] for f in faces]
    if beat["layout"] == "mix":
        # The face box shows x 200-880, y 640-1460 of a frame placed behind it. Instagram covers all but its top 460 px, so the face goes there.
        s, y = float(np.clip(270 / tall, 0.65, 1.4)), np.median(a[:, 1] + a[:, 3] * 0.35)
        px = max(min(540, 200 + x * s), 880 - (W - x) * s)
        py = max(min(903, 640 + y * s), 1460 - (H - y) * s)
        return {"from": [round(x), round(y)], "to": [round(px), round(py)], "scale": round(s, 3), "head": 0}, faces
    # Zooming from the bottom edge lifts the chin and never shows an empty border.
    scale = max(beat.get("zoom", 1.0), (H - caption + 12) / max(1, H - chin))
    if beat.get("visual") and not beat.get("person"):
        scale = min(scale, max((H - 600) / (H - hair) / 1.03, (H - caption + 12) / max(1, H - chin)))
    scale = float(np.clip(scale, 1, 1.5))
    side = np.clip((540 - x * scale) / (1 - scale), 0, W) if scale > 1.001 else 540
    # Beat.tsx zooms every second clip in by 0.14. Words behind the head are placed for that tighter shot, or the hair would hide them.
    tight = scale + (0.14 if len(beat["clips"]) > 1 else 0)
    return {"from": [round(side), H], "to": [round(side), H], "scale": round(scale, 3), "head": round(H - (H - hair) * tight * 1.015)}, faces


def smooth_edges(guide, p, r, eps):
    import cv2

    k = (2 * r + 1, 2 * r + 1)
    mg, mp_ = cv2.blur(guide, k), cv2.blur(p, k)
    a = (cv2.blur(guide * p, k) - mg * mp_) / (cv2.blur(guide * guide, k) - mg * mg + eps)
    return cv2.blur(a, k) * guide + cv2.blur(mp_ - a * mg, k)


def cut_out(project, jobs, kind):
    """Writes build/person/<version>/<frame>.webp, the person without the room, for the beats that need it."""
    version = next((j["props"]["cutout"] for j in jobs if j["props"]["cutout"]), None)
    if not version:
        return
    folder = project / "build" / "person" / version
    folder.mkdir(parents=True, exist_ok=True)
    runs = []
    for j in jobs:
        if not j["props"]["cutout"]:
            continue
        still = int(j["props"]["frames"] * 0.6)
        for c in j["props"]["clips"]:
            wanted = range(c["src"], c["src"] + c["frames"])
            if kind == "still":
                wanted = [c["src"] + still - c["from"]] if c["from"] <= still < c["from"] + c["frames"] else []
            if any(not (folder / f"{n:05d}.webp").exists() for n in wanted):
                runs.append((wanted[0], wanted[-1] + 1))
    if not runs:
        return
    if not importlib.util.find_spec("mediapipe"):
        raise SystemExit("cutting out the person needs `uv run --group matte`")
    import cv2
    import mediapipe as mp
    from mediapipe.tasks.python import BaseOptions, vision
    from PIL import Image

    boxes = (load(project / "media" / "face.json") or {}).get("boxes") or [[0, 0, 0, 0, 160]]
    options = vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=model("person")), output_confidence_masks=True)
    with vision.ImageSegmenter.create_from_options(options) as segmenter:
        for start, end in runs:
            read = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(max(0, start - 0.5) / FPS), "-i", str(project / "media" / "source.mp4"),
                                     "-frames:v", str(end - start), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
            # The model sees only 256 pixels a side, so empty space above the head is left out.
            part = boxes[start // STEP : end // STEP + 1] or boxes[-1:]
            top = int(max(0, min(b[4] for b in part) - 160)) // 2
            before = None
            for n in range(start, end):
                data = read.stdout.read(W * H * 3)
                if len(data) != W * H * 3:
                    raise SystemExit(f"footage ended before frame {n}")
                frame = np.frombuffer(data, np.uint8).reshape(H, W, 3)
                small = cv2.resize(frame, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
                view = small[top:].copy()
                room = segmenter.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=view)).confidence_masks[0].numpy_view().squeeze()
                p = np.zeros((H // 2, W // 2), np.float32)
                p[top:] = 1 - room
                grey = cv2.cvtColor(small, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
                p = np.clip((smooth_edges(grey, p, 6, 1e-3) - 0.42) / 0.3, 0, 1)
                # Blending with the last frame calms the edges, but on a fast hand it would leave a ghost.
                before = p if before is None else np.where(np.abs(p - before) > 0.35, p, 0.88 * p + 0.12 * before)
                alpha = (cv2.resize(before, (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1) * 255).astype(np.uint8)
                count, label, stats, _ = cv2.connectedComponentsWithStats((alpha > 60).astype(np.uint8))
                for i in range(1, count):
                    if stats[i, 4] < stats[1:, 4].max() * 0.02:
                        alpha[label == i] = 0
                part_file = folder / f"{n:05d}.part"
                Image.fromarray(np.dstack([frame, cv2.GaussianBlur(alpha, (3, 3), 0)])).save(part_file, "WEBP", quality=90, method=1)
                part_file.replace(folder / f"{n:05d}.webp")
            read.stdout.close()
            read.wait()
            print(f"cut out frames {start} to {end - 1}", flush=True)
