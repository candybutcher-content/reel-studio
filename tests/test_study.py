import subprocess

import numpy as np
import pytest

from editor.project import ROOT, load
from editor.study import study


def reel(tmp_path, frames, audio=False):
    video = tmp_path / "test.mkv"
    sound = ["-f", "lavfi", "-i", "sine=duration=1"] if audio else []
    subprocess.run([
        "ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "160x96", "-r", "24",
        "-i", "-", *sound, "-c:v", "ffv1", str(video),
    ], input=frames.tobytes(), check=True)
    out = tmp_path / "study"
    result = study(video, out, "test")
    assert load(out / "study.json") == result
    for jpg in ("shots.jpg", "opening.jpg"):
        assert (out / jpg).read_bytes().startswith(b"\xff\xd8")
    return result


def test_cuts(tmp_path):
    frames = np.full((48, 96, 160, 3), 255, np.uint8)
    frames[:12] = [255, 0, 0]
    frames[12:24] = [0, 130, 0]
    frames[24:36, ::8, 10:150] = 0
    frames[36:, 4::10, 30:140] = 0
    result = reel(tmp_path, frames)
    assert [s["start"] for s in result["shots"]] == pytest.approx([0, 0.5, 1, 1.5], abs=1 / 24)
    assert result["sound"] is result["speech"] is None
    assert result["rhythm"]["median"] == 0.5
    assert result["size"] == [160, 96]
    assert all(s["motion"] == 0 for s in result["shots"])
    assert result["shots"][-1]["colors"][1]["share"] > 0.05


def test_second_sheet(tmp_path):
    frames = np.zeros((41 * 8, 96, 160, 3), np.uint8)
    frames.reshape(41, 8, 96, 160, 3)[1::2] = 255
    assert reel(tmp_path, frames)["rhythm"]["shots"] == 41
    assert (tmp_path / "study/shots-2.jpg").read_bytes().startswith(b"\xff\xd8")


def test_continuous_shot(tmp_path):
    y, x = np.indices((96, 160))
    frames = np.empty((48, 96, 160, 3), np.uint8)
    for i in range(48):
        zoom = 1 + i / 240
        frames[i] = (((x - 80) // (12 * zoom) + (y - 48) // (12 * zoom)) % 2 * 180)[..., None]
        frames[i, 72:] = 255 * (i % 2)
    frames[23] = 255
    result = reel(tmp_path, frames)
    assert result["rhythm"]["first_cut"] is None
    assert result["shots"][0]["motion"] > 0


def test_shake_and_gesture(tmp_path):
    frame = np.random.default_rng(1).integers(0, 256, (96, 160, 3), dtype=np.uint8)
    frames = np.repeat(frame[None], 24, 0)
    frames[6:12] = np.roll(frame, (5, -8), axis=(0, 1))
    frames[16:, 20:60, 68:91] = [220, 150, 110]
    assert reel(tmp_path, frames)["rhythm"]["shots"] == 1


def luminance(color):
    rgb = np.array(list(bytes.fromhex(color[1:]))) / 255
    return sum(weight * (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
               for weight, c in zip([0.2126, 0.7152, 0.0722], rgb))


@pytest.mark.parametrize("level", [8, 245])
def test_contrast(tmp_path, level):
    frames = np.full((12, 96, 160, 3), level, np.uint8)
    frames[:, :, :30, 2] = min(255, level + 25)
    reel(tmp_path, frames)
    style = load(tmp_path / "study/style.json")
    clay = load(ROOT / "styles/clay.json")
    assert style.keys() == clay.keys()
    assert style["fonts"] == clay["fonts"] and style["captions"] == clay["captions"]
    colors = style["colors"]
    for key, ratio in [("paper", 7), ("accent", 3)]:
        assert (luminance(colors[key]) + 0.05) / (luminance(colors["ink"]) + 0.05) >= ratio


def test_sound_and_accent(tmp_path, monkeypatch):
    words = [{"w": "hi", "s": 0.1, "e": 0.3}, {"w": "there", "s": 0.6, "e": 0.9}]
    monkeypatch.setattr("editor.study.listen", lambda wav, model: words)
    frames = np.full((24, 96, 160, 3), [215, 130, 70], np.uint8)
    frames[12:] = 10
    frames[:, :, :24] = [80, 110, 180]
    result = reel(tmp_path, frames, True)
    assert result["speech"] == {"words": words, "first_word": 0.1, "cuts_on_words": 1, "wpm": 240}
    assert result["sound"]["music_bed"]
    assert result["sound"]["floor_db"] == pytest.approx(-21, abs=0.2)
    assert -23 < result["sound"]["lufs"] < -20
    assert result["sound"]["peak"] == pytest.approx(-18, abs=0.2)
    assert load(tmp_path / "study/style.json")["colors"]["accent"] == "#506EB4"


def test_bad_input(tmp_path):
    with pytest.raises(SystemExit, match="video"):
        study(ROOT / "styles/clay.json", tmp_path, "bad")
