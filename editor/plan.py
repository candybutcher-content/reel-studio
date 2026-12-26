import re
import shutil

import numpy as np

from .media import ffmpeg, file_hash
from .project import FPS, H, ROOT, W, load, save

PACE = 3.44  # words a second, measured on reel 1


def is_plan(project):
    return bool((load(project / "media" / "source.json") or {}).get("plan"))


def guess_words(text):
    tokens = text.split()
    size = [len(re.sub(r"\W", "", t)) + 2 for t in tokens]
    rest = [0.45 if t[-1] in ".?!" else 0.2 if t[-1] in ",;:" else 0 for t in tokens]
    speak = len(tokens) / PACE - sum(rest) * 0.5
    t, words = 0.15, []
    for token, s, r in zip(tokens, size, rest):
        e = t + speak * s / sum(size)
        words.append({"w": token, "s": round(t, 3), "e": round(e, 3)})
        t = e + r * 0.5
    return words


def stand_in():
    y, x = np.mgrid[0:H:2, 0:W:2]
    head = ((x - 540) / 215) ** 2 + ((y - 900) / 285) ** 2 < 1
    body = ((x - 540) / 470) ** 2 + ((y - 1880) / 560) ** 2 < 1
    neck = (abs(x - 540) < 95) & (y > 1100) & (y < 1450)
    img = np.empty((H // 2, W // 2, 3), np.uint8)
    img[:] = (96, 84, 74)
    img[body | neck] = (62, 54, 48)
    img[head] = (150, 131, 115)
    return img


def make_plan(project):
    home = ROOT / "reels" / project.name
    mine = load(project / "board.json", {})
    project.mkdir(parents=True, exist_ok=True)
    if (home / "script.txt").exists():
        shutil.copyfile(home / "script.txt", project / "script.txt")
    if board := load(home / "board.json"):
        # The look is adjusted in the player, so a fresh plan must not undo it.
        if "look" in mine:
            board |= {"look": mine["look"], "style": mine["style"]}
        save(project / "board.json", board)
    if not (project / "script.txt").exists():
        raise SystemExit(f"write the spoken words in {home / 'script.txt'} first")
    words = guess_words((project / "script.txt").read_text(encoding="utf-8"))
    frames = round((words[-1]["e"] + 0.4) * FPS)
    media = project / "media"
    media.mkdir(exist_ok=True)
    picture = project / "media" / "stand-in.ppm"
    img = stand_in()
    picture.write_bytes(b"P6 %d %d 255\n" % (img.shape[1], img.shape[0]) + img.tobytes())
    source = ("-loop", "1", "-framerate", FPS, "-i", picture, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-frames:v", frames, "-t", frames / FPS)
    video = ("-pix_fmt", "yuv420p", "-c:v", "libx264", "-preset", "ultrafast", "-g", "15")
    ffmpeg(*source, "-vf", f"scale={W}:{H}", *video, media / "source.mp4")
    ffmpeg(*source, *video, "-c:a", "aac", "-movflags", "+faststart", media / "preview.mp4")
    ffmpeg("-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", frames / FPS, "-c:a", "pcm_s16le", media / "voice.wav")
    save(project / "words.json", words)
    save(project / "cut.json", [{"id": "plan", "start": 0, "end": frames, "keep": True, "reason": ""}])
    save(media / "source.json", {"id": "plan" + file_hash(media / "voice.wav"), "plan": True, "frames": frames, "clips": [], "peaks": [0.0] * (frames * 50 // FPS)})
    return len(words), frames
