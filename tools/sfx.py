import wave
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1] / "engine"
SR = 48000
rng = np.random.default_rng(7)
out = ROOT / "public" / "sfx"
out.mkdir(parents=True, exist_ok=True)


def save(name, x):
    x = x / np.abs(x).max() * 0.9
    fade = np.minimum(1, (len(x) - np.arange(len(x))) / 240)
    pcm = (x * fade * 32767).astype(np.int16)
    with wave.open(str(out / f"{name}.wav"), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(pcm.tobytes())


def t(sec):
    return np.arange(int(sec * SR)) / SR


def lowpass(x, cut):
    k = np.exp(-2 * np.pi * cut / SR)
    y = np.zeros_like(x)
    for i in range(1, len(x)):
        y[i] = (1 - k[i]) * x[i] + k[i] * y[i - 1]
    return y


tt = t(0.42)
sweep = 400 + 3800 * np.sin(np.pi * tt / 0.42) ** 2
save("whoosh", lowpass(rng.normal(size=len(tt)), sweep) * np.sin(np.pi * tt / 0.42) ** 2)

tt = t(0.16)
f = 520 * np.exp(-tt * 9) + 300
save("pop", np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 34))

tt = t(0.07)
save("tick", np.sin(2 * np.pi * 1450 * tt) * np.exp(-tt * 90) + 0.2 * rng.normal(size=len(tt)) * np.exp(-tt * 160))

tt = t(0.3)
f = 70 + 120 * np.exp(-tt * 40)
save("thud", np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 14) + 0.25 * rng.normal(size=len(tt)) * np.exp(-tt * 70))

tt = t(0.05)
save("click", np.sin(2 * np.pi * 2300 * tt) * np.exp(-tt * 140))

tt = t(0.9)
save("rise", sum(np.sin(2 * np.pi * fr * tt) / (i + 1) for i, fr in enumerate([392, 587, 784, 1175])) * np.sin(np.pi * tt / 0.9) ** 2 * 0.6)

n = rng.normal(128, 26, (256, 256)).clip(0, 255).astype(np.uint8)
grain = np.dstack([n, n, n, np.full_like(n, 16)])
Image.fromarray(grain, "RGBA").save(ROOT / "public" / "grain.png")
rng2 = np.random.default_rng(11)


def sweep_noise(sec, lo, hi, power=2):
    tt = t(sec)
    env = np.sin(np.pi * tt / sec) ** power
    return lowpass(rng2.normal(size=len(tt)), lo + (hi - lo) * env) * env


save("whoosh2", sweep_noise(0.28, 700, 6000))
save("whoosh3", sweep_noise(0.5, 200, 2200, 3))
save("swish", sweep_noise(0.18, 1500, 9000, 1))
tt = t(0.24)
save("whip", sweep_noise(0.24, 300, 7000, 4) + 0.15 * np.sin(2 * np.pi * np.cumsum(300 + 2500 * tt / 0.24) / SR) * np.sin(np.pi * tt / 0.24) ** 4)

for i, fr in enumerate([1100, 1350, 1650, 1250]):
    tt = t(0.06)
    save(f"tap{i + 1}", np.sin(2 * np.pi * fr * tt) * np.exp(-tt * 110) + 0.08 * rng2.normal(size=len(tt)) * np.exp(-tt * 200))

tt = t(0.12)
burst = rng2.normal(size=len(tt)) * (np.exp(-tt * 120) + np.exp(-np.maximum(tt - 0.06, 0) * 120) * (tt > 0.06))
save("shutter", burst + 0.4 * np.sin(2 * np.pi * 900 * tt) * np.exp(-tt * 60))

tt = t(0.35)
gate = (rng2.random(len(tt) // 600 + 1) > 0.45).repeat(600)[: len(tt)]
save("glitch", np.sign(np.sin(2 * np.pi * 180 * tt * (1 + 0.5 * np.sin(2 * np.pi * 23 * tt)))) * gate * np.exp(-tt * 4) + 0.3 * rng2.normal(size=len(tt)) * gate)

tt = t(0.9)
save("ding", sum(np.sin(2 * np.pi * fr * tt) * np.exp(-tt * d) / (i + 1) for i, (fr, d) in enumerate([(1568, 5), (2352, 7), (3136, 9), (4704, 12)])))

tt = t(0.7)
f = 40 + 90 * np.exp(-tt * 9)
save("boom", np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 5) + 0.3 * lowpass(rng2.normal(size=len(tt)), np.full(len(tt), 900.0)) * np.exp(-tt * 18))

tt = t(0.03)
save("key", lowpass(rng2.normal(size=len(tt)), np.full(len(tt), 5000.0)) * np.exp(-tt * 220))
print("ok")
