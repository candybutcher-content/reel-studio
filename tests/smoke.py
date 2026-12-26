"""End-to-end check on synthetic footage. Runs on GitHub Actions: python tests/smoke.py"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "projects" / "smoke"
LINES = [
    "My computer writes openers and here is.",
    "My computer writes openers and here is how it works.",
    "There were three big problems to solve.",
    "The first problem was that screenshots were blocked.",
    "Follow for more builds like this one.",
]


def sh(*cmd):
    print("$", *cmd, flush=True)
    r = subprocess.run([str(c) for c in cmd], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    print(r.stdout, flush=True)
    r.check_returncode()
    return r.stdout


def editor(*args):
    return sh(sys.executable, "-m", "editor", *args)


def footage():
    parts = []
    for i, line in enumerate(LINES):
        wav = P / f"line{i}.wav"
        sh("espeak-ng", "-v", "en-us", "-s", "150", "-w", wav, line)
        parts += ["-i", wav]
    graph = "".join(f"[{i}:a]aresample=48000,apad=pad_dur=0.9[p{i}];" for i in range(len(LINES)))
    graph += "".join(f"[p{i}]" for i in range(len(LINES))) + f"concat=n={len(LINES)}:v=0:a=1,adelay=500[a]"
    sh("ffmpeg", "-v", "error", "-y", *parts, "-f", "lavfi", "-i", "testsrc2=size=720x1280:rate=25", "-filter_complex", graph,
       "-map", f"{len(LINES)}:v", "-map", "[a]", "-shortest", "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", P / "raw" / "01-take.mp4")
    # A second clip of 77 frames: its length does not round evenly, which once added a frame of drift per clip.
    sh("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=30", "-f", "lavfi", "-i", "anullsrc=r=48000",
       "-frames:v", "77", "-t", "2.566667", "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", P / "raw" / "02-tail.mp4")


def board(title, said):
    return {"style": "clay", "stopwatch": True, "checklist": ["Problems", "Fix"], "beats": [
        {"id": "hook", "anchor": " ".join(said[0][:2]), "layout": "face", "motion": "two words slam in", "sfx": [{"name": "boom"}],
         "visual": {"type": "slam", "props": {"lines": ["OPENERS ON", "AUTOPILOT"]}, "cues": said[0][1:3]}},
        {"id": "three", "anchor": " ".join(said[1][:2]), "layout": "mix", "sfx": [{"name": "whoosh"}], "ticks": 1,
         "visual": {"type": "number", "props": {"value": 3, "label": "big problems"}}},
        {"id": "blocked", "anchor": " ".join(said[2][:3]), "layout": "full", "title": title, "missing": "screen recording of the block",
         "visual": {"type": "versus", "props": {"left": {"title": "App", "lines": ["blocks capture"]}, "right": {"title": "Bot", "lines": ["sees nothing"]}, "winner": "left"}}},
        {"id": "follow", "anchor": " ".join(said[3][:2]), "layout": "face", "visual": {"type": "follow", "props": {}}},
    ]}


editor("new", "smoke")
footage()
editor("cut", "smoke", "--model", "base")
cut = json.loads((P / "cut.json").read_text(encoding="utf-8"))
assert cut[0]["reason"] == "retake" and all(s["keep"] for s in cut[1:]), "only the abandoned first take should be dropped"

# The robot voice is sometimes misheard, so beats are anchored to the words that were heard.
words = json.loads((P / "words.json").read_text(encoding="utf-8"))
said = [[w["w"] for w in words if s["start"] <= (w["s"] + w["e"]) * 15 < s["end"]] for s in cut if s["keep"]]
(P / "board.json").write_text(json.dumps(board("NO SCREENSHOTS", said)), encoding="utf-8")
assert "PROBLEM" not in editor("board", "smoke")
editor("stills", "smoke")
assert "reused 0" in editor("render", "smoke")
(P / "board.json").write_text(json.dumps(board("BLOCKED", said)), encoding="utf-8")
out = editor("render", "smoke")
assert "rendered blocked; reused 3" in out, "a change to one beat must render only that beat"
editor("stills", "smoke")
sh("ffmpeg", "-v", "error", "-y", "-i", P / "out" / "final.mp4", "-vf", "fps=2,scale=216:-1,tile=8x5", "-frames:v", "1", P / "out" / "sheet.png")
level = sh("ffmpeg", "-hide_banner", "-i", P / "out" / "final.mp4", "-af", "volumedetect", "-vn", "-f", "null", "-")
mean = float(level.split("mean_volume:")[1].split()[0])
assert -30 < mean < -8, f"final mix has a mean volume of {mean} dB"
found = json.loads((P / "out" / "check.json").read_text(encoding="utf-8"))
assert not any("black" in w or "silent" in w for w in found), found
editor("study", "smoke", P / "out" / "final.mp4")
assert (P / "references" / "final" / "shots.jpg").exists()
print("smoke test passed")
