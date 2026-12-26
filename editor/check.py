import re
import subprocess

import numpy as np

from .media import read_wav
from .project import FPS

RATE = 48000
HOP = RATE // FPS


def decode(path, *args):
    result = subprocess.run(["ffmpeg", "-nostats", "-hide_banner", "-i", str(path), *args, "-"],
                            capture_output=True, check=True)
    return result.stdout, result.stderr.decode(errors="replace")


def runs(mask, minimum):
    edges = np.flatnonzero(np.diff(mask, prepend=False, append=False))
    return [(a, b) for a, b in edges.reshape(-1, 2) if b - a >= minimum]


def picture(path, frames):
    data, log = decode(path, "-an", "-vf", "scale=180:320,format=gray,freezedetect=n=0.002:d=0.65",
                       "-f", "rawvideo")
    pixels = np.frombuffer(data, np.uint8).reshape(-1, 180 * 320)
    black = runs((pixels < 9).mean(axis=1) >= 0.99, 2)
    frozen = []
    for event, time in re.findall(r"freeze_(start|end): (\S+)", log):
        frame = round(float(time) * FPS)
        if event == "start":
            frozen.append((frame, frames))
        else:
            frozen[-1] = (frozen[-1][0], frame)
    return black, frozen


def sound(path):
    data, log = decode(path, "-vn", "-af", "ebur128=peak=true", "-ac", "1", "-ar", str(RATE), "-f", "f32le")
    summary = log.rsplit("Summary:", 1)[1]
    loudness = float(re.search(r"I:\s+(\S+) LUFS", summary)[1])
    peak = float(re.search(r"Peak:\s+(\S+) dBFS", summary)[1])
    samples = np.frombuffer(data, "<f4")
    return samples, loudness, peak


def buried(props, audio, spoken, voice):
    reference = np.zeros_like(audio)
    for c in props["clips"]:
        a, b = c["from"] * HOP, c["src"] * HOP
        n = min(c["frames"] * HOP, len(audio) - a, len(voice) - b)
        if n > 0:
            reference[a:a + n] = voice[b:b + n]
    for effect in sorted(props["sfx"], key=lambda s: s["at"]):
        a = effect["at"] * HOP
        window = slice(a, a + round(0.4 * RATE))
        mask = spoken[window]
        if not mask.any():
            continue
        original = np.mean(reference[window][mask] ** 2)
        added = np.mean(audio[window][mask] ** 2) - original
        if original > 1e-5 and added >= original * 10 ** 0.6:
            yield (a + np.argmax(mask)) / RATE, f"the {effect['name']} sound effect drowns out the voice"
            return


def cutouts(project, props):
    folder = project / "build" / "person" / props["cutout"]
    if not folder.is_dir():
        return
    try:
        from PIL import Image
    except ImportError:
        return

    missing, shares = [], {}
    present = False
    for c in props["clips"]:
        for i in range(c["frames"]):
            frame = c["from"] + i
            path = folder / f"{c['src'] + i:05d}.webp"
            if not path.is_file():
                missing.append(frame)
                continue
            present = True
            if frame % 3 == 0:
                with Image.open(path) as image:
                    shares[frame] = np.asarray(image.getchannel("A")).mean() / 255 if "A" in image.getbands() else 1
    if present and missing:
        yield missing[0] / FPS, "a person cutout frame is missing"
    if shares:
        median = np.median(list(shares.values()))
        for frame, share in shares.items():
            if share < median / 2 or share > median * 2:
                yield frame / FPS, "the visible size of the person cutout jumps"
                break


def check(project, jobs) -> list[str]:
    path = project / "out" / "final.mp4"
    frames = sum(j["frames"] for j in jobs)
    black, frozen = picture(path, frames)
    audio, loudness, peak = sound(path)
    peak_sample = np.argmax(np.abs(audio[:frames * HOP]))
    source = project / "media" / "voice.wav"
    voice = read_wav(source)[0] if source.exists() and any(j["props"]["sfx"] for j in jobs) else None
    step = RATE // 100
    power = (audio[:len(audio) // step * step].reshape(-1, step) ** 2).mean(axis=1)
    silent = runs(power < 1e-5, 60)
    warnings = []
    start = 0
    for job in jobs:
        props = job["props"]
        end = start + job["frames"]
        issues = []
        if start == 0 and not -16 <= loudness <= -12:
            issues.append((0, f"the reel's loudness is {loudness:g} LUFS, outside -16 to -12 LUFS"))
        if peak > -1 and start * HOP <= peak_sample < end * HOP:
            issues.append((peak_sample / RATE - start / FPS, f"the reel's true peak is {peak:g} dBFS, above -1 dBFS"))
        for a, b in black:
            if a < end and b > start:
                issues.append((max(0, a - start) / FPS, "the picture is black"))
                break
        limit = 21 if props["layout"] == "face" else 75
        for a, b in frozen:
            left, right = max(start, a), min(end, b)
            if right - left >= limit and not any(x <= left and y >= right for x, y in black):
                issues.append(((left - start) / FPS, "the picture is frozen"))
                break
        samples = audio[start * HOP:end * HOP]
        spoken = np.zeros(len(samples), bool)
        for word in props["words"]:
            spoken[round(word["s"] * RATE):round(word["e"] * RATE)] = True
        for a, b in silent:
            left, right = max(0, a * step - start * HOP), b * step - start * HOP
            # Word times are loose at the edges, so a short overlap is a normal pause.
            if right > left and spoken[left:right].sum() >= 0.3 * RATE:
                issues.append(((left + np.argmax(spoken[left:right])) / RATE, "the audio is silent during speech"))
                break
        if voice is not None and props["sfx"]:
            issues.extend(buried(props, samples, spoken, voice))
        if props.get("cutout"):
            issues.extend(cutouts(project, props))
        for time, message in sorted(issues):
            warnings.append(f"{job['id']} {start / FPS + time:.1f} s: {message}")
        start = end
    return warnings
