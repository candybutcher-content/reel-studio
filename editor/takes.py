from collections import namedtuple
from difflib import SequenceMatcher
from math import log2
from statistics import median

import numpy as np

from .project import norm

FILLERS = {"um", "uh", "uhm", "hmm", "mm", "er", "erm", "ah"}
LOOKAHEAD, WINDOW = 6, 25.0
Take = namedtuple("Take", "start stop text stumbles")


def clean(tokens):
    text = []
    for word in tokens:
        if not word or word in FILLERS:
            continue
        if text and len(text[-1]) >= 2 and word.startswith(text[-1]) and len(text[-1]) <= len(word) - 2:
            text.pop()
        text.append(word)
        for n in range(1, min(3, len(text) // 2) + 1):
            if text[-2 * n : -n] == text[-n:]:
                del text[-n:]
                break
    return tuple(text)


def spans(groups, tokens, parts, i):
    raw = []
    text = ()
    for j in range(i, min(i + LOOKAHEAD, len(groups))):
        if groups[j][0]["s"] - groups[i][0]["s"] >= WINDOW:
            break
        part = parts[j]
        if len(part) >= 3 and text[:3] == part[:3]:
            break
        raw.extend(tokens[j])
        if part:
            text = clean(raw)
            yield Take(i, j + 1, text, len(raw) - len(text))
        if groups[j][-1]["w"].endswith((".", "?", "!")):
            break


def same(a, b):
    # A changed article or a name heard differently ("cloud", "Claude") is still the same line.
    return a == b or {a, b} <= {"a", "an", "the"} or min(len(a), len(b)) >= 5 and SequenceMatcher(None, a, b, autojunk=False).ratio() >= 0.7


def overlap(a, b):
    if len(a) > len(b):
        a, b = b, a
    n = len(a)
    if n < 3 or not same(a[0], b[0]):
        return 0
    if all(map(same, a, b)):
        return n
    if n >= 4 and all(map(same, a[:-1], b)) and (b[n - 1].startswith(a[-1]) or
                                           n == len(b) and a[-1].startswith(b[-1])):
        return n - 1
    if a[-1] != b[-1] or n < 0.7 * len(b):
        return 0
    matched = sum(m.size for m in SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
    return matched if matched >= max(3, 0.8 * n) else 0


def attempts(groups, candidates, used, i):
    options = candidates[i]
    found = []
    for j in range(i + 1, len(groups)):
        # Counted from the latest attempt, so a line tried many times stays one line.
        near = found[-1].start if found else i
        if j > near + LOOKAHEAD or groups[j][0]["s"] - groups[near][0]["s"] >= WINDOW:
            break
        if j in used or not candidates[j] or found and j < found[-1].stop:
            continue
        best = 0
        for a in options:
            if a.stop > j or any(k in used for k in range(a.start, a.stop)):
                continue
            for b in candidates[j]:
                if any(k in used for k in range(j, b.stop)):
                    break
                match = overlap(a.text, b.text)
                if match > best:
                    best, first, later = match, a, b
        if best:
            if not found:
                found.append(first)
            found.append(later)
            options = [max(found, key=lambda t: len(t.text))]
    return found


def sound(group, samples, rate):
    start, end = group[0]["s"], group[-1]["e"]
    audio = samples[int(start * rate):int(end * rate)]
    level = float(np.sqrt(np.mean(audio ** 2))) if len(audio) else 0
    clipped = np.count_nonzero(np.abs(audio) >= 0.99) > len(audio) * 0.001
    return (end - start) / len(group), level, clipped


def penalty(take, groups, stats, pace, level):
    words = [w for g in groups[take.start:take.stop] for w in g]
    pause = max(b["s"] - a["e"] for a, b in zip(words, words[1:]))
    speeds, levels, clips = zip(*stats[take.start:take.stop])
    speed = median(speeds)
    volume = median(levels)
    timing = abs(log2(max(speed, 1e-6) / pace)) if pace else 0
    gain = abs(log2(max(volume, 1e-6) / level)) if level else 0
    return (take.stumbles + min(1, max(0, (pause - 0.25) * 3)) + 2 * any(clips)
            + min(1, max(0, timing - 0.1)) + min(1, max(0, gain - 1)))


def scripted(takes, lines):
    matches = []
    end = 0
    for k, word in enumerate(lines):
        if k < end or word != takes[0].text[0]:
            continue
        match = max((t.text for t in takes if lines[k:k + len(t.text)] == t.text), key=len, default=())
        if match:
            matches.append(match)
            end = k + len(match)
    return matches


def retakes(groups, samples, rate, script):
    tokens = [[norm(w["w"]) for w in g] for g in groups]
    parts = [clean(g) for g in tokens]
    candidates = [list(spans(groups, tokens, parts, i)) if p else [] for i, p in enumerate(parts)]
    lines = tuple(filter(None, map(norm, script or [])))
    vocab = set(lines)
    stats = [sound(g, samples, rate) for g in groups]
    pace = median(s[0] for s in stats) if stats else 0
    level = median(s[1] for s in stats) if stats else 0
    used, dropped = set(), {}
    for i, options in enumerate(candidates):
        if i in used or not options:
            continue
        takes = attempts(groups, candidates, used, i)
        if not takes:
            continue
        for t in takes:
            used.update(range(t.start, t.stop))
        matches = scripted(takes, lines)
        if len(matches) >= len(takes):
            continue
        coverage = {t: vocab.intersection(w for g in tokens[t.start:t.stop] for w in g) for t in takes}
        required = set().union(*coverage.values())
        eligible = [t for t in takes if coverage[t] == required]
        if len(eligible) < max(1, len(matches)):
            continue
        full = max((t.text for t in takes), key=lambda x: (len(x), len(x[-1])))
        exact = any(t.text in matches for t in eligible)
        costs = {}
        for t in eligible:
            missing = len(full) - len(t.text)
            if len(t.text) == len(full) and full[-1] != t.text[-1] and full[-1].startswith(t.text[-1]):
                missing = 1
            if exact:
                missing = int(t.text not in matches)
            costs[t] = 3 * missing + penalty(t, groups, stats, pace, level)
        # Half a stumble lets the last take win close calls but a single clear fault breaks the tie.
        winners = []
        for _ in range(max(1, len(matches))):
            limit = min(costs.values()) + 0.5
            winner = next(t for t in reversed(costs) if costs[t] <= limit)
            winners.append(winner)
            del costs[winner]
        for t in takes:
            if t not in winners:
                for k in range(t.start, t.stop):
                    dropped[k] = winners[0].start
    return dropped
