import re
from difflib import SequenceMatcher

import numpy as np

from .project import FPS, norm

GAP = 0.35
PRE, POST = 0.06, 0.10
REACH = 0.25
FILLERS = {"um", "uh", "uhm", "hmm", "mm", "er", "erm", "ah"}
LOOKAHEAD, WINDOW = 6, 25.0


def phrases(words):
    out = []
    for w in words:
        prev = out[-1][-1] if out else None
        gap = w["s"] - prev["e"] if prev else 0
        if prev is None or gap > GAP or (gap > 0.12 and re.search(r"[.?!]$", prev["w"])):
            out.append([])
        out[-1].append(w)
    return out


def is_retake(first, later):
    a, b = [norm(w["w"]) for w in first], [norm(w["w"]) for w in later]
    n = min(len(a), len(b))
    if n < 3 or len(a) > len(b) + 3:
        return False
    if n == 3:
        return a[:3] == b[:3]
    return a[:2] == b[:2] and SequenceMatcher(None, a[:n], b[:n], autojunk=False).ratio() >= 0.8


def loud_frames(samples, rate):
    hop = rate // 100
    n = len(samples) // hop
    rms = np.sqrt(np.mean(samples[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-10)
    db = 20 * np.log10(rms)
    return db > max(np.percentile(db, 12) + 11, -46)


def tighten(words, samples, rate):
    # Whisper stretches a word across the pause next to it, which hides dead air and glues two takes together.
    loud = loud_frames(samples, rate)
    out = []
    for w in words:
        a, b = int(w["s"] * 100), min(len(loud), int(w["e"] * 100))
        runs, start = [], None
        for i in range(a, b + 1):
            if i < b and not loud[i]:
                start = i if start is None else start
            elif start is not None:
                runs.append((i - start, start, i))
                start = None
        length, p, q = max(runs, default=(0, 0, 0))
        before, after = loud[a:p].sum(), loud[q:b].sum()
        if length >= 25 and before + after:
            w = {**w, "e": p / 100} if before >= after else {**w, "s": q / 100}
        out.append(w)
    return out


def unheard(words, samples, rate):
    # Whisper sometimes skips a whole sentence. Sound of this length between two words is probably speech.
    loud = loud_frames(samples, rate)
    edges = [0, *(int(t * 100) for w in words for t in (w["s"], w["e"])), len(loud)]
    spans = []
    for a, b in zip(edges[::2], edges[1::2]):
        hits = np.flatnonzero(loud[a:b])
        if len(hits) >= 60:
            spans.append(((a + int(hits[0])) / 100, (a + int(hits[-1]) + 1) / 100))
    return spans


def reach(loud, t, step, limit):
    # Whisper ends words early; follow the sound so endings are not clipped.
    i = int(t * 100)
    moved = 0
    while moved < REACH * 100 and 0 <= i + step < len(loud) and loud[i + step] and (i + step) * step < limit * 100 * step:
        i += step
        moved += 1
    return t + step * moved / 100


def autocut(words, samples, rate, frames):
    loud = loud_frames(samples, rate)
    groups = phrases(words)
    segs = []
    for i, g in enumerate(groups):
        reason = ""
        if all(norm(w["w"]) in FILLERS for w in g):
            reason = "filler"
        elif any(is_retake(g, later) and later[0]["s"] - g[0]["s"] < WINDOW for later in groups[i + 1 : i + 1 + LOOKAHEAD]):
            reason = "retake"
        lo = groups[i - 1][-1]["e"] if i else 0.0
        hi = groups[i + 1][0]["s"] if i + 1 < len(groups) else frames / FPS
        start = max(lo, reach(loud, g[0]["s"], -1, lo) - PRE)
        end = min(hi, reach(loud, g[-1]["e"], 1, hi) + POST)
        a = max(segs[-1]["end"] if segs else 0, round(start * FPS))
        b = min(frames, max(a + 1, round(end * FPS)))
        if b > a:
            segs.append({"id": f"s{a:05d}", "start": a, "end": b, "keep": not reason, "reason": reason})
    for a, b in unheard(words, samples, rate):
        a = max([round(a * FPS), *(s["end"] for s in segs if s["start"] < a * FPS)])
        b = min([round(b * FPS), frames, *(s["start"] for s in segs if s["start"] >= a)])
        if b - a >= FPS // 2:
            segs.append({"id": f"s{a:05d}", "start": a, "end": b, "keep": False, "reason": "sound, no words"})
    return sorted(segs, key=lambda s: s["start"])


def check_cut(segs, frames):
    seen, last = set(), 0
    for s in segs:
        a, b = s.get("start"), s.get("end")
        if type(a) is not int or type(b) is not int or type(s.get("keep")) is not bool:
            raise ValueError("start and end must be whole frames and keep must be true or false")
        if not isinstance(s.get("id"), str) or s["id"] in seen:
            raise ValueError("every segment needs its own id")
        if not last <= a < b <= frames:
            raise ValueError(f"segment {s['id']} overlaps its neighbour or leaves the footage")
        seen.add(s["id"])
        last = b


def align(script, heard):
    times = [None] * len(script)
    matcher = SequenceMatcher(None, [norm(w) for w in script], [norm(h["w"]) for h in heard], autojunk=False)
    for op, a0, a1, b0, b1 in matcher.get_opcodes():
        if op == "equal" or (op == "replace" and a1 - a0 == b1 - b0):
            for k in range(a1 - a0):
                times[a0 + k] = (heard[b0 + k]["s"], heard[b0 + k]["e"])
    i = 0
    while i < len(times):
        if times[i] is not None:
            i += 1
            continue
        j = i
        while j < len(times) and times[j] is None:
            j += 1
        lo = times[i - 1][1] if i else 0.0
        hi = times[j][0] if j < len(times) else heard[-1]["e"]
        step = max(0, hi - lo) / (j - i)
        for k in range(i, j):
            times[k] = (lo + step * (k - i), lo + step * (k - i + 1))
        i = j
    return [{"w": w, "s": round(s, 3), "e": round(e, 3)} for w, (s, e) in zip(script, times)]


def timeline(segs, words, script=None):
    clips, out, cursor = [], [], 0
    for s in segs:
        if not s["keep"]:
            continue
        a, b = s["start"], s["end"]
        clips.append({"from": cursor, "frames": b - a, "src": a})
        for w in words:
            if a <= (w["s"] + w["e"]) / 2 * FPS < b:
                out.append({
                    "w": w["w"],
                    "s": round((max(w["s"] * FPS, a) - a + cursor) / FPS, 3),
                    "e": round((min(w["e"] * FPS, b) - a + cursor) / FPS, 3),
                })
        cursor += b - a
    warning = ""
    if script and out:
        match = SequenceMatcher(None, [norm(w) for w in script], [norm(w["w"]) for w in out], autojunk=False).ratio()
        if match >= 0.85:
            out = align(script, out)
        else:
            warning = f"script.txt matches only {match:.0%} of the cut, so captions use the transcript"
    return {"frames": cursor, "clips": clips, "words": out, "warning": warning}
