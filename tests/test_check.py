import sys
import wave
from contextlib import nullcontext
from types import SimpleNamespace

import numpy as np
import pytest

from editor.check import check
from editor.media import ffmpeg


def job(name, frames, layout="face", src=0, **props):
    return {"id": name, "frames": frames, "props": {
        "words": [], "layout": layout, "sfx": [], "cutout": None,
        "clips": [{"from": 0, "frames": frames, "src": src}], **props,
    }}


def tone(frames, amplitude=0.28, frequency=1000):
    return amplitude * np.sin(2 * np.pi * frequency * np.arange(frames * 1600) / 48000)


def wav(path, samples):
    path.parent.mkdir(exist_ok=True)
    with wave.open(str(path), "wb") as f:
        f.setparams((1, 2, 48000, 0, "NONE", ""))
        f.writeframes((samples * 32767).astype("<i2").tobytes())


def reel(project, samples, video="testsrc2=", filters="null"):
    path = project / "out" / "final.mp4"
    path.parent.mkdir()
    wav(project / "mix.wav", samples)
    ffmpeg("-f", "lavfi", "-i", f"{video}s=96x160:r=30",
           "-i", project / "mix.wav", "-vf", filters, "-frames:v", len(samples) // 1600,
           "-c:v", "libx264", "-c:a", "aac", "-b:a", "192k", path)
    return path


def test_good(tmp_path):
    voice = tone(45, 0.18)
    wav(tmp_path / "media" / "voice.wav", voice)
    path = reel(tmp_path, voice + 0.35 * tone(45, 0.6, 700))
    before = path.read_bytes()
    beat = job("good", 45, words=[{"s": 0, "e": 1.5}], sfx=[{"at": 3, "name": "pop", "volume": 0.35}], cutout="absent")
    assert check(tmp_path, [beat]) == []
    assert path.read_bytes() == before


def test_loud_and_peak(tmp_path):
    reel(tmp_path, np.r_[tone(15), tone(30, 0.98)])
    warnings = check(tmp_path, [job("first", 15), job("last", 30)])
    assert any("loudness" in w for w in warnings)
    assert any(w.startswith("last ") and "true peak" in w for w in warnings)


def test_quiet_and_silent(tmp_path):
    reel(tmp_path, np.r_[tone(15, 0.04), np.zeros(48000)])
    jobs = [job("first", 15), job("last", 30, words=[{"s": 0.1, "e": 0.95}], sfx=[{"at": 3, "name": "pop"}])]
    warnings = check(tmp_path, jobs)
    assert any("loudness" in w for w in warnings)
    assert "last 0.6 s: the audio is silent during speech" in warnings
    jobs[1]["props"]["words"] = []
    assert len(check(tmp_path, jobs)) == 1


def test_voice_across_cut(tmp_path):
    source = np.r_[tone(30, 0.3), tone(6, 0.06), tone(15, 0.3), tone(6, 0.06)]
    wav(tmp_path / "media" / "voice.wav", source)
    mixed = tone(12, 0.06) + tone(12, 0.31, 600)
    reel(tmp_path, np.r_[tone(21), mixed, tone(12)])
    beat = job("last", 30, words=[{"s": 0.2, "e": 0.6}],
               sfx=[{"at": i, "name": "pop", "volume": 1} for i in (6, 7)],
               clips=[{"from": 0, "src": 24, "frames": 12}, {"from": 12, "src": 51, "frames": 6},
                      {"from": 18, "src": 0, "frames": 12}])
    jobs = [job("first", 15), beat]
    assert check(tmp_path, jobs) == ["last 0.7 s: the pop sound effect drowns out the voice"]
    beat["props"]["words"] = [{"s": 0, "e": 0.2}]
    assert check(tmp_path, jobs) == []


def test_black(tmp_path):
    reel(tmp_path, tone(45), filters="drawbox=c=black:t=fill:enable='eq(n,4)+between(n,21,22)'")
    assert check(tmp_path, [job("first", 15), job("last", 30)]) == ["last 0.7 s: the picture is black"]


@pytest.mark.parametrize("layout,frames,frozen", [
    ("face", 20, False), ("face", 21, True), ("mix", 45, False), ("full", 74, False), ("full", 75, True),
])
def test_freeze(tmp_path, layout, frames, frozen):
    reel(tmp_path, tone(frames), "color=c=0x15110D:", "drawbox=x=20:y=10:w=10:h=10:c=white:t=fill")
    assert check(tmp_path, [job("card", frames, layout)]) == (["card 0.0 s: the picture is frozen"] if frozen else [])


def test_cutouts(tmp_path, monkeypatch):
    reel(tmp_path, tone(30))
    folder = tmp_path / "build" / "person" / "v1"
    folder.mkdir(parents=True)
    jobs = [job("first", 15), job("last", 15, src=100, cutout="v1")]
    try:
        from PIL import Image
    except ImportError:
        Image = None

    alpha = {106: 10, 109: 240}
    for frame in range(100, 115):
        if frame == 101:
            continue
        path = folder / f"{frame:05d}.webp"
        if Image:
            Image.new("RGBA", (8, 8), (0, 0, 0, alpha.get(frame, 100))).save(path)
        else:
            path.touch()

    with monkeypatch.context() as patch:
        patch.setitem(sys.modules, "PIL", None)
        assert check(tmp_path, jobs) == []

    if not Image:
        def open_image(path):
            value = alpha.get(int(path.stem), 100)
            return nullcontext(SimpleNamespace(getbands=lambda: "RGBA", getchannel=lambda channel: [value]))

        monkeypatch.setitem(sys.modules, "PIL", SimpleNamespace(Image=SimpleNamespace(open=open_image)))
    assert check(tmp_path, jobs) == [
        "last 0.5 s: a person cutout frame is missing",
        "last 0.7 s: the visible size of the person cutout jumps",
    ]


def test_short_gap_and_missing_voice(tmp_path):
    reel(tmp_path, np.r_[tone(15), np.zeros(24000), tone(15)])
    beat = job("good", 45, words=[{"s": 0, "e": 1.5}], sfx=[{"at": 0, "name": "pop"}])
    assert check(tmp_path, [beat]) == []
