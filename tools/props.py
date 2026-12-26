"""Sculpts the monochrome props of the poster style. Usage: python tools/props.py [size] [name ...]"""
import subprocess
import sys
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parents[1] / "engine" / "public" / "props"
V = lambda *a: np.array(a, np.float32)
norm = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)


def turn(p, axis, deg):
    a, b = [(1, 2), (2, 0), (0, 1)]["xyz".index(axis)]
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    q = p.copy()
    q[:, a], q[:, b] = c * p[:, a] + s * p[:, b], -s * p[:, a] + c * p[:, b]
    return q


def box(p, c, half, r=0.03):
    q = np.abs(p - V(*c)) - V(*half) + r
    return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(axis=1), 0) - r


def ball(p, c, r):
    return np.linalg.norm(p - V(*c), axis=1) - r


def rod(p, a, b, r):
    a, b = V(*a), V(*b)
    t = np.clip((p - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1)[:, None]
    return np.linalg.norm(p - a - t * (b - a), axis=1) - r


def disc(p, c, r, h, axis=1, edge=0.02):
    q = p - V(*c)
    flat = np.linalg.norm(np.delete(q, axis, 1), axis=1)
    d = np.stack([flat - r, np.abs(q[:, axis]) - h], 1) + edge
    return np.minimum(d.max(1), 0) + np.linalg.norm(np.maximum(d, 0), axis=1) - edge


def ring(p, c, big, small, axis=1):
    q = p - V(*c)
    flat = np.linalg.norm(np.delete(q, axis, 1), axis=1) - big
    return np.hypot(flat, q[:, axis]) - small


def path(p, points, r):
    return np.min([rod(p, a, b, r) for a, b in zip(points, points[1:])], axis=0)


# Every prop returns (distance, brightness) pairs.
def door(p):
    p = p * V(-1, 1, 1)
    leaf = turn(p - V(-0.56, 0, 0), "y", 38) + V(-0.56, 0, 0)
    slab = box(leaf, (0, 0, 0), (0.54, 1.12, 0.06), 0.02)
    for y, h in ((0.55, 0.38), (-0.5, 0.42)):
        for x in (-0.25, 0.25):
            slab = np.maximum(slab, -box(leaf, (x, y, 0.07), (0.17, h, 0.04), 0.01))
    frame = np.maximum(box(p, (0, 0.03, 0), (0.74, 1.3, 0.13)), -box(p, (0, -0.06, 0), (0.58, 1.2, 0.5), 0.0))
    knob = np.minimum(ball(leaf, (0.42, -0.02, 0.16), 0.075), rod(leaf, (0.42, -0.02, 0), (0.42, -0.02, 0.14), 0.03))
    return [(slab, 0.8), (frame, 0.4), (knob, 1.0), (box(p, (0, -1.3, 0.1), (0.86, 0.05, 0.3)), 0.6)]


def plug(p):
    p = turn(p, "z", 28)
    body = box(p, (0, 0.05, 0), (0.44, 0.46, 0.27), 0.14)
    grooves = np.min([box(p, (0, y, 0), (0.6, 0.02, 0.6), 0.0) for y in (-0.15, -0.03, 0.09)], axis=0)
    body = np.maximum(body, -np.maximum(grooves, -box(p, (0, 0, 0), (0.41, 0.6, 0.24), 0.12)))
    prongs = np.min([box(p, (x, 0.78, 0), (0.065, 0.34, 0.03), 0.015) for x in (-0.2, 0.2)], axis=0)
    neck = rod(p, (0, -0.4, 0), (0, -0.62, 0), 0.13)
    t = np.linspace(0, 1, 22)
    cord = [(0.42 * np.sin(t_ * 5.2) * t_, -0.62 - 0.95 * t_, 0.25 * np.sin(t_ * 4)) for t_ in t]
    return [(body, 0.75), (prongs, 1.0), (np.minimum(neck, path(p, cord, 0.065)), 0.35)]


def recipe(p):
    p = turn(turn(p, "z", 7), "y", 22)
    page = box(p, (0, 0, 0.05), (0.78, 1.05, 0.05), 0.02)
    lines = [box(p, (-0.1 if i % 3 == 2 else 0, 0.36 - i * 0.2, 0.1), (0.42 if i % 3 == 2 else 0.54, 0.022, 0.02), 0.0) for i in range(7)]
    head = box(p, (-0.14, 0.7, 0.1), (0.4, 0.07, 0.025), 0.0)
    rings = np.min([ring(p, (x, 1.03, 0.0), 0.12, 0.026, 0) for x in np.linspace(-0.62, 0.62, 7)], axis=0)
    return [(page, 0.95), (box(p, (0, -0.01, -0.08), (0.83, 1.1, 0.06), 0.03), 0.3), (np.minimum(head, np.min(lines, axis=0)), 0.12), (rings, 0.7)]


def pizza_parts(p, y):
    angle = np.degrees(np.arctan2(p[:, 2], p[:, 0]))
    # Distance to the missing slice between 28 and 72 degrees, negative inside it.
    edge = np.minimum(np.abs(np.sin(np.radians(angle - 28))), np.abs(np.sin(np.radians(angle - 72)))) * np.hypot(p[:, 0], p[:, 2])
    slice_ = np.where((angle > 28) & (angle < 72), -edge, edge)
    gap = lambda d: np.maximum(d, -slice_)
    toppings = [disc(p, (r * np.cos(a), y + 0.075, r * np.sin(a)), 0.115, 0.025) for r, a in
                [(0.55, 1.9), (0.6, 2.9), (0.52, 3.9), (0.6, 4.8), (0.55, 5.75), (0.22, 2.6), (0.2, 4.9)]]
    return [(gap(disc(p, (0, y, 0), 0.82, 0.05)), 0.85), (gap(ring(p, (0, y + 0.03, 0), 0.82, 0.085)), 0.5), (gap(np.min(toppings, axis=0)), 0.2)]


def pizza(p):
    return pizza_parts(turn(p, "x", 48) / 1.2, 0)


def pizzabox(p):
    p = turn(turn(p, "x", 24), "y", 28) - V(0, -0.45, 0)
    tray = np.maximum(box(p, (0, 0, 0), (0.95, 0.13, 0.95), 0.02), -box(p, (0, 0.1, 0), (0.89, 0.16, 0.89), 0.0))
    lid = turn(p - V(0, 0.13, -0.95), "x", -68)
    lid = np.maximum(box(lid, (0, 0, 0.95), (0.95, 0.09, 0.95), 0.02), -box(lid, (0, -0.06, 0.95), (0.89, 0.09, 0.89), 0.0))
    return [(tray, 0.75), (lid, 0.7), *((d * 0.95, c) for d, c in pizza_parts(p / 0.95, 0.0))]


def robot(p):
    p = turn(p, "y", -24)
    head = box(p, (0, 0.68, 0), (0.46, 0.34, 0.34), 0.1)
    eyes = np.minimum(ball(p, (-0.18, 0.72, 0.31), 0.095), ball(p, (0.18, 0.72, 0.31), 0.095))
    mouth = box(p, (0, 0.48, 0.34), (0.17, 0.025, 0.03), 0.0)
    dark = np.min([mouth, *(box(p, (x, 0.02, 0.33), (0.018, 0.14, 0.03), 0.0) for x in np.linspace(-0.22, 0.22, 6))], axis=0)
    body = box(p, (0, -0.12, 0), (0.42, 0.42, 0.3), 0.08)
    arms = np.minimum(path(p, [(-0.44, 0.1, 0), (-0.72, -0.16, 0.1), (-0.5, -0.3, 0.52)], 0.075), path(p, [(0.44, 0.1, 0), (0.74, 0.32, 0.05), (0.8, 0.76, 0.12)], 0.075))
    legs = np.min([rod(p, (x, -0.5, 0), (x, -0.98, 0), 0.09) for x in (-0.2, 0.2)] + [box(p, (x, -1.06, 0.08), (0.17, 0.09, 0.25), 0.05) for x in (-0.2, 0.2)], axis=0)
    horn = np.minimum(rod(p, (0, 1, 0), (0, 1.22, 0), 0.025), ball(p, (0, 1.26, 0), 0.075))
    mail = turn(p - V(0.82, 0.95, 0.15), "z", -14)
    flap = np.minimum(rod(mail, (-0.31, 0.2, 0.05), (0, -0.03, 0.05), 0.013), rod(mail, (0.31, 0.2, 0.05), (0, -0.03, 0.05), 0.013))
    return [(np.minimum(head, body), 0.7), (eyes, 1.0), (dark, 0.05), (np.minimum(arms, legs), 0.4), (horn, 0.9), (box(mail, (0, 0, 0), (0.33, 0.22, 0.045), 0.015), 0.98), (flap, 0.15)]


def scroll(p):
    p = turn(turn(p, "y", 24), "z", -5)
    bend = p - np.stack([p[:, 0] * 0, p[:, 0] * 0, 0.06 * np.sin(p[:, 1] * 4)], 1)
    sheet = box(bend, (0, 0, 0), (0.62, 1.12, 0.022), 0.01) * 0.8
    lines = np.min([box(bend, (0.0 if i % 4 else -0.08, 0.92 - i * 0.115, 0.024), (0.5 if i % 4 else 0.42, 0.016, 0.012), 0.0) for i in range(17)], axis=0) * 0.8
    rolls = np.minimum(rod(p, (-0.62, 1.16, 0), (0.62, 1.16, 0), 0.13), rod(p, (-0.62, -1.16, 0.05), (0.62, -1.16, 0.05), 0.13))
    knobs = np.min([ball(p, (x, y, 0.02), 0.1) for x in (-0.76, 0.76) for y in (1.16, -1.16)], axis=0)
    return [(np.minimum(sheet, rolls), 0.92), (lines, 0.1), (knobs, 0.3)]


def notes(p):
    out = []
    for i, (x, y, tilt) in enumerate([(-0.55, 0.6, 7), (0.55, 0.52, -6), (-0.5, -0.56, -5), (0.58, -0.6, 8)]):
        q = turn(turn(p - V(x, y, 0.05 * i), "z", tilt), "x", -14)
        out += [(box(q, (0, 0, 0), (0.45, 0.45, 0.03), 0.015), 0.95), (np.minimum(box(q, (0, 0.1, 0.03), (0.3, 0.024, 0.015), 0.0), box(q, (-0.07, -0.05, 0.03), (0.23, 0.024, 0.015), 0.0)), 0.1), (np.minimum(ball(q, (0, 0.36, 0.11), 0.07), rod(q, (0, 0.36, 0), (0, 0.36, 0.1), 0.02)), 0.25)]
    return out


def snake(p):
    p = turn(turn(p, "x", 30), "y", -20)
    cells = [(-0.9, -0.6), (-0.9, -0.24), (-0.9, 0.12), (-0.54, 0.12), (-0.18, 0.12), (-0.18, -0.24), (-0.18, -0.6), (0.18, -0.6), (0.54, -0.6), (0.54, -0.24), (0.54, 0.12), (0.54, 0.48)]
    body = np.min([box(p, (x, y, 0), (0.165, 0.165, 0.165), 0.05) for x, y in cells[:-1]], axis=0)
    head = box(p, (0.54, 0.5, 0), (0.2, 0.2, 0.2), 0.06)
    eyes = np.minimum(ball(p, (0.46, 0.6, 0.19), 0.05), ball(p, (0.62, 0.6, 0.19), 0.05))
    food = ball(p, (0.54, 1.0, 0), 0.15)
    return [(body, 0.6), (head, 0.9), (eyes, 0.05), (food, 1.0)]


PROPS = {"door": (door, 1.5), "plug": (plug, 1.68), "recipe": (recipe, 1.35), "pizza": (pizza, 1.2), "pizzabox": (pizzabox, 1.75),
         "robot": (robot, 1.45), "scroll": (scroll, 1.45), "notes": (notes, 1.25), "snake": (snake, 1.3)}


def sample(scene, p):
    parts = scene(p)
    d = np.stack([d for d, _ in parts])
    i = d.argmin(0)
    return d[i, np.arange(len(p))], np.array([c for _, c in parts], np.float32)[i]


def march(scene, o, ray, steps, far):
    t, live = np.zeros(len(o), np.float32), np.arange(len(o))
    hit, near = np.zeros(len(o), bool), np.ones(len(o), np.float32)
    for _ in range(steps):
        if not len(live):
            break
        d, _c = sample(scene, o[live] + ray[live] * t[live, None])
        near[live] = np.minimum(near[live], 9 * d / np.maximum(t[live], 0.02))
        hit[live[d < 0.0015]] = True
        t[live] += d * 0.85
        live = live[(d >= 0.0015) & (t[live] < far)]
    return t, hit, np.clip(near, 0, 1)


def render(name, size):
    scene, reach = PROPS[name]
    n = size * 2
    y, x = np.mgrid[reach : -reach : n * 1j, -reach : reach : n * 1j].astype(np.float32)
    eye = V(0, 0.35, 6.5)
    o = np.repeat(eye[None], n * n, 0)
    ray = norm(np.stack([x.ravel(), y.ravel(), np.zeros(n * n, np.float32)], 1) - eye).astype(np.float32)
    # Rays start near the object so that few steps are wasted on empty space.
    o += ray * 4.2
    t, hit, _ = march(scene, o, ray, 110, 5)
    p = (o + ray * t[:, None])[hit]
    e = 0.002
    grad = np.stack([sample(scene, p + V(*d))[0] - sample(scene, p - V(*d))[0] for d in ((e, 0, 0), (0, e, 0), (0, 0, e))], 1)
    normal = norm(grad + 1e-9)
    albedo = sample(scene, p)[1]
    key = np.repeat(norm(V(-0.65, 0.8, 0.75))[None], len(p), 0)
    _, blocked, soft = march(scene, p + normal * 0.012, key, 45, 3)
    light = np.maximum((normal * key).sum(1), 0) * np.where(blocked, 0, soft)
    closed = sum((0.09 * k - sample(scene, p + normal * 0.09 * k)[0]) / 2**k for k in (1, 2, 3))
    fill = np.clip(1 - 3.2 * closed, 0.1, 1) * (0.5 + 0.5 * normal[:, 1])
    shine = np.maximum((normal * norm(key - ray[hit])).sum(1), 0) ** 40 * light
    rim = np.maximum((normal * norm(V(0.9, 0.15, -0.35))).sum(1), 0) ** 2
    tone = albedo * (1.02 * light + 0.3 * fill + 0.22 * rim) + 0.3 * shine
    grey = np.zeros(n * n, np.float32)
    grey[hit] = np.clip(tone, 0, 1) ** 0.8
    shrink = lambda a: a.reshape(size, 2, size, 2).mean((1, 3))
    alpha = shrink(hit.astype(np.float32).reshape(n, n))
    grey = shrink(grey.reshape(n, n)) / np.maximum(alpha, 0.01)
    # A 45 degree dot screen in the mid tones gives the look of a printed photo.
    v, u = np.mgrid[0:size, 0:size] * (np.pi / 5.5) / np.sqrt(2)
    dots = (np.sin(u + v) * np.sin(u - v) + 1) / 2
    grain = np.random.default_rng(1).normal(0, 0.018, grey.shape)
    grey = np.clip(grey + (dots - 0.5) * 0.3 * np.clip(4 * grey * (1 - grey), 0, 1) + grain, 0.03, 0.97)
    rgba = np.dstack([grey, grey * 0.985, grey * 0.95, alpha])
    OUT.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{size}x{size}", "-i", "-", "-c:v", "libwebp", "-quality", "82", str(OUT / f"{name}.webp")],
                   input=(rgba * 255).astype(np.uint8).tobytes(), check=True)


if __name__ == "__main__":
    size = int(sys.argv[1]) if len(sys.argv) > 1 else 900
    for name in sys.argv[2:] or PROPS:
        render(name, size)
        print(name, flush=True)
