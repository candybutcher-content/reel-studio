import re
import subprocess
from colorsys import rgb_to_hsv
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from .media import probe, read_wav
from .project import ROOT, load, save


def decode(video):
    try:
        info = probe(video, "stream=codec_type,width,height,avg_frame_rate,r_frame_rate:stream_side_data=rotation:stream_disposition=attached_pic:format=duration")
        stream = next(s for s in info["streams"] if s["codec_type"] == "video" and not s["disposition"]["attached_pic"])
        rate = stream["avg_frame_rate"]
        fps = float(Fraction(stream["r_frame_rate"] if rate == "0/0" else rate))
        if fps <= 0 or "duration" not in info["format"]:
            raise ValueError
        w, h = stream["width"], stream["height"]
        if any(d.get("rotation", 0) % 180 for d in stream.get("side_data_list", [])):
            w, h = h, w
        width, height = [max(8, round(80 * x / max(w, h)) * 2) for x in (w, h)]
        data = subprocess.check_output([
            "ffmpeg", "-v", "error", "-i", str(video), "-map", "0:V:0", "-vf", f"scale={width}:{height}:flags=fast_bilinear",
            "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-",
        ])
        if not data:
            raise ValueError
    except (subprocess.CalledProcessError, StopIteration, ValueError, ZeroDivisionError):
        raise SystemExit(f"cannot read video: {video}") from None
    audio = any(s["codec_type"] == "audio" for s in info["streams"])
    return np.frombuffer(data, np.uint8).reshape(-1, height, width, 3), [w, h], fps, audio


def residual(a, b):
    best = np.abs(a - b).sum(2)
    for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        best = np.minimum(best, np.abs(a - np.roll(b, (dy, dx), (0, 1))).sum(2))
    return best.mean() / 3


def shifted(a, b, score):
    if score < 35 and max(residual(a, b), residual(b, a)) < score * 0.25:
        return True
    cross = np.fft.fft2(a.mean(2)) * np.fft.fft2(b.mean(2)).conj()
    corr = np.fft.ifft2(cross / np.maximum(abs(cross), 1e-6)).real
    y, x = np.unravel_index(corr.argmax(), corr.shape)
    h, w = corr.shape
    y, x = min(y, y - h, key=abs), min(x, x - w, key=abs)
    if not (x or y) or abs(x) > w / 4 or abs(y) > h / 4:
        return False
    left = a[max(y, 0):h + min(y, 0), max(x, 0):w + min(x, 0)]
    right = b[max(-y, 0):h - max(y, 0), max(-x, 0):w - max(x, 0)]
    return np.abs(left - right).mean() < score * 0.55


def detect(frames, fps):
    h, w = frames.shape[1:3]
    top = h * 3 // 16 * 4
    scores = np.zeros(len(frames))
    motion = np.zeros(len(frames))
    spread = np.zeros(len(frames))
    prev = frames[0].astype(np.int16)
    for i, frame in enumerate(frames[1:], 1):
        diff = np.abs(frame - prev)
        motion[i] = diff.mean() / 255
        blocks = diff[:top, :w // 4 * 4].reshape(4, top // 4, 4, w // 4, 3).mean((1, 3, 4))
        scores[i] = blocks.mean()
        spread[i] = (blocks >= 5).sum()
        prev = frame.astype(np.int16)

    cuts = []
    for i in np.flatnonzero((scores >= 6) & (spread >= 8)):
        i = int(i)
        # Twice local motion in half the tiles rejects gestures while keeping sparse screen edits above codec noise.
        if scores[i] < 2 * np.percentile(scores[max(0, i - 4):i + 5], 35):
            continue
        a, b = frames[i - 1:i + 1, :top].astype(np.int16)
        if i + 1 < len(frames) and np.abs(frames[i + 1, :top] - a).mean() < scores[i] * 0.45:
            continue
        if i > 1 and np.abs(frames[i - 2, :top] - b).mean() < scores[i] * 0.45:
            continue
        # Big words that spring in change most of the picture for a few frames right after a cut.
        if i - (cuts[-1] if cuts else 0) < fps / 4:
            continue
        if not shifted(a, b, scores[i]):
            cuts.append(i)
    return [0, *cuts, len(frames)], motion


def palette(pixels):
    rgb = pixels.reshape(-1, 3).astype(np.int32)
    bins = (rgb >> 5) @ [64, 8, 1]
    counts = np.bincount(bins)
    means = np.array([np.bincount(bins, c) for c in rgb.T]).T / np.maximum(counts[:, None], 1)
    return [(means[i].round().astype(int), counts[i] / len(rgb)) for i in counts.argsort()[::-1] if counts[i]]


def hex_color(rgb):
    return "#%02X%02X%02X" % tuple(rgb)


def light(rgb):
    c = rgb / 255
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4) @ [0.2126, 0.7152, 0.0722]


def draft(frames, median):
    style = load(ROOT / "styles/clay.json")
    colors = palette(frames[::max(1, len(frames) // 100)])
    strong = [c for c, share in colors if share >= 0.01] or [c for c, _ in colors[:4]]
    ink, paper = min(strong, key=light), max(strong, key=light)
    while light(ink) > 0.09:
        ink = (ink * 0.9).astype(int)

    def readable(c, ratio):
        while light(c) + 0.05 < ratio * (light(ink) + 0.05):
            c = np.ceil(c * 0.95 + 255 * 0.05).astype(int)
        return c

    def rank(c):
        hue, sat, value = rgb_to_hsv(*(c / 255))
        skin = 0 <= hue * 360 <= 48 and 0.12 <= sat <= 0.85
        return sat >= 0.15 and value >= 0.15 and not skin, sat, value

    paper = readable(paper, 7)
    accent = readable(max(strong, key=rank), 3)
    style["colors"].update(ink=hex_color(ink), paper=hex_color(paper), accent=hex_color(accent),
                           accentLight=hex_color((accent + 255) // 2), card=hex_color((9 * ink + paper) // 10))
    style["motion"]["stiffness"] = round(80 + 240 / (1 + median))
    return style


def sheet(path, frames, columns, offset=0):
    n, h, w, _ = frames.shape
    columns = min(columns, n)
    rows = (n + columns - 1) // columns
    labels = [str(offset + i + 1).rjust(len(str(offset + n))) for i in range(n)]
    filters = ["pad=iw:ih+16:0:16"]
    bars = [(0, 0, 8, 2), (6, 0, 2, 7), (6, 5, 2, 7), (0, 10, 8, 2),
            (0, 5, 2, 7), (0, 0, 2, 7), (0, 5, 8, 2)]
    for col, digits in enumerate(zip(*labels)):
        for segment, (x, y, width, height) in zip(("02356789", "01234789", "013456789", "0235689", "0268", "045689", "2345689"), bars):
            when = "+".join(f"eq(n,{i})" for i, digit in enumerate(digits) if digit in segment)
            if when:
                filters.append(f"drawbox={2 + col * 10 + x}:{2 + y}:{width}:{height}:white:fill:enable='{when}'")
    filters.append(f"tile={columns}x{rows}:nb_frames={n}:padding=3")
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-i", "-",
        "-vf", ",".join(filters), "-frames:v", "1", "-q:v", "2", str(path),
    ], input=frames.tobytes(), check=True)


def listen(wav, model):
    from faster_whisper import WhisperModel

    whisper = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=4)
    segments, _ = whisper.transcribe(str(wav), word_timestamps=True)
    return [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)}
            for s in segments for w in s.words if w.word.strip()]


def soundtrack(video, model, cuts):
    with TemporaryDirectory() as folder:
        wav = Path(folder) / "speech.wav"
        result = subprocess.run([
            "ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-map", "0:a:0",
            "-af", "aresample=48000:async=1:first_pts=0,aformat=channel_layouts=stereo,ebur128=peak=sample:framelog=verbose",
            "-ac", "1", "-ar", "16000", str(wav),
        ], capture_output=True, check=True)
        summary = result.stderr.decode(errors="replace").split("Summary:")[-1]
        samples, rate = read_wav(wav)
        words = listen(wav, model)
    hop = rate // 20
    frames = samples[:len(samples) // hop * hop].reshape(-1, hop)
    if not len(frames):
        frames = samples[None, :]
    db = 10 * np.log10((frames ** 2).mean(1) + 1e-12)
    floor, median = np.percentile(db, [10, 50])
    sound = {
        "lufs": float(re.search(r"I:\s+(\S+) LUFS", summary)[1]),
        "peak": max(-120, float(re.search(r"Peak:\s+(\S+)", summary)[1])),
        "floor_db": round(float(floor), 2), "music_bed": bool(median > -120 and median - floor <= 12),
    }
    speaking = sum(w["e"] - w["s"] for w in words)
    hits = sum(any(abs(t - w["s"]) <= 0.120001 for w in words) for t in cuts)
    return sound, {
        "words": words, "wpm": round(len(words) * 60 / speaking) if speaking else 0,
        "first_word": words[0]["s"] if words else None, "cuts_on_words": round(hits / len(cuts), 3) if cuts else 0,
    }


def study(video: Path, out: Path, name: str, model="base") -> dict:
    frames, size, fps, audio = decode(video)
    bounds, motion = detect(frames, fps)
    shots, mids = [], []
    for a, b in zip(bounds, bounds[1:]):
        mids.append((a + b) // 2)
        colors = palette(frames[a:b:max(1, (b - a) // 10)])
        shots.append({
            "start": round(a / fps, 4), "end": round(b / fps, 4),
            "colors": [{"hex": hex_color(c), "share": round(float(s), 4)} for c, s in colors[:4]],
            "motion": round(float(motion[a + 1:b].mean()), 5) if b > a + 1 else 0,
        })
    out.mkdir(parents=True, exist_ok=True)
    for i in range(0, len(mids), 40):
        sheet(out / ("shots.jpg" if not i else f"shots-{i // 40 + 1}.jpg"), frames[mids[i:i + 40]], 5, i)
    opening = [int(i * fps / 6) for i in range(18) if i * fps / 6 < len(frames)]
    sheet(out / "opening.jpg", frames[opening], 6)
    duration = shots[-1]["end"]
    cuts = [s["start"] for s in shots[1:]]
    lengths = np.diff(bounds) / fps
    median = round(float(np.median(lengths)), 4)
    sound, speech = soundtrack(video, model, cuts) if audio else (None, None)
    result = {
        "name": name, "duration": duration, "size": size, "fps": fps, "shots": shots,
        "rhythm": {
            "shots": len(shots), "median": median, "shortest": round(float(lengths.min()), 4),
            "longest": round(float(lengths.max()), 4), "first_cut": cuts[0] if cuts else None,
            "cuts_per_10s": round(10 * len(cuts) / duration, 3),
        },
        "sound": sound, "speech": speech,
    }
    save(out / "study.json", result)
    save(out / "style.json", draft(frames, median))
    return result
