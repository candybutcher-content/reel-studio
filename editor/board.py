import hashlib
import json
import re

from .media import file_hash
from .person import framing
from .project import ENGINE, FPS, ROOT, SAFE, load, norm

LAYOUTS = {"face", "mix", "full"}
PERSON = {"behind", "silhouette", "cutout"}
MIN_BEAT, MAX_BEAT = 1.8, 4.5


def find(words, phrase, start=0):
    target = [norm(w) for w in phrase.split() if norm(w)]
    have = [norm(w["w"]) for w in words]
    for i in range(start, len(have) - len(target) + 1):
        if target and have[i : i + len(target)] == target:
            return i
    return None


def draft(tl):
    words, beats, start, ids = tl["words"], [], 0, set()
    for i, w in enumerate(words):
        length = w["e"] - words[start]["s"]
        left = words[-1]["e"] - w["e"]
        sentence = re.search(r"[.?!]$", w["w"]) and length >= MIN_BEAT and left >= 1
        clause = re.search(r"[,;:]$", w["w"]) and length >= MIN_BEAT * 1.4 and left >= 1
        if not (sentence or clause or length >= MAX_BEAT or i == len(words) - 1):
            continue
        opening = [x["w"] for x in words[start : min(i + 1, start + 4)]]
        base = slug = "-".join(filter(None, map(norm, opening[:3]))) or "beat"
        n = 2
        while slug in ids:
            slug, n = f"{base}-{n}", n + 1
        ids.add(slug)
        beats.append({"id": slug, "anchor": " ".join(opening), "layout": "face", "zoom": [1.0, 1.18][len(beats) % 2]})
        start = i + 1
    return {"style": "clay", "beats": beats}


def resolve(board, tl):
    words, clips, total = tl["words"], tl["clips"], tl["frames"]
    problems, placed, cursor, ids = [], [], 0, set()
    for n, b in enumerate(board["beats"]):
        if not re.fullmatch(r"[\w-]+", b.get("id") or "") or b["id"] in ids:
            problems.append(f"beat {n + 1}: id must be unique and use letters, digits, - or _")
            continue
        ids.add(b["id"])
        if b.get("layout") not in LAYOUTS:
            problems.append(f"{b['id']}: layout must be one of {', '.join(sorted(LAYOUTS))}")
            continue
        if b["layout"] != "face" and not b.get("visual"):
            problems.append(f"{b['id']}: layout {b['layout']} needs a visual")
        if b.get("person") and (b["person"] not in PERSON or b["layout"] != "face"):
            problems.append(f"{b['id']}: person must be one of {', '.join(sorted(PERSON))}, on a face beat")
        i = find(words, b.get("anchor") or "", cursor)
        if i is None:
            problems.append(f"{b['id']}: opening words \"{b.get('anchor', '')}\" are not in the cut after the previous beat")
            continue
        cursor = i + 1
        frame = round(words[i]["s"] * FPS)
        # A beat that opens a segment starts on the cut itself, not a few frames into it.
        cut = max((c["from"] for c in clips if c["from"] <= frame), default=0)
        if i == 0 or words[i - 1]["e"] * FPS <= cut + 1:
            frame = cut
        placed.append((0 if not placed else frame, i, b))
    beats = []
    for n, (start, first, b) in enumerate(placed):
        end, last = (placed[n + 1][0], placed[n + 1][1]) if n + 1 < len(placed) else (total, len(words))
        if end <= start:
            problems.append(f"{b['id']}: no footage left between its opening words and the next beat")
            continue
        local = words[first if n else 0 : last]
        beat = {
            **b,
            "from": start,
            "frames": end - start,
            "clips": [
                {"from": max(c["from"], start) - start,
                 "frames": min(c["from"] + c["frames"], end) - max(c["from"], start),
                 "src": c["src"] + max(0, start - c["from"]),
                 "fadeIn": c["from"] >= start, "fadeOut": c["from"] + c["frames"] <= end}
                for c in clips if c["from"] < end and c["from"] + c["frames"] > start
            ],
            "words": [{"w": w["w"], "s": round(max(0, w["s"] - start / FPS), 3), "e": round(w["e"] - start / FPS, 3)} for w in local],
        }
        cue = lambda phrase: place_cue(beat, phrase, problems)
        if b.get("visual"):
            beat["visual"] = {**b["visual"], "cues": [cue(c) for c in b["visual"].get("cues") or []]}
        beat["sfx"] = [{"name": s["name"], "at": cue(s["on"]) if "on" in s else round(s.get("at", 0) * FPS),
                        "volume": s.get("volume", 0.35)} for s in b.get("sfx") or []]
        beats.append(beat)
    return beats, problems


def place_cue(beat, phrase, problems):
    i = find(beat["words"], phrase)
    if i is None:
        problems.append(f"{beat['id']}: cue \"{phrase}\" is not spoken in this beat")
        return 0
    return round(beat["words"][i]["s"] * FPS)


def progress(board, beats):
    items = board.get("checklist") or []
    done = 0
    for b in beats:
        yield {"items": items, "before": done, "after": (done := max(done, b.get("ticks", done)))} if items else None


def digest(*parts):
    h = hashlib.sha1()
    for p in parts:
        h.update(p if isinstance(p, bytes) else json.dumps(p, sort_keys=True).encode())
    return h.hexdigest()[:12]


LOOK = {"size": (44, 90), "words": (1, 5), "y": (1100, 1400), "snap": (80, 320)}


def check_look(look):
    if not isinstance(look, dict) or set(look) - {"style", "accent", *LOOK}:
        raise ValueError("unknown look setting")
    if not re.fullmatch(r"[\w-]+", look.get("style", "clay")) or not (ROOT / "styles" / f"{look.get('style', 'clay')}.json").exists():
        raise ValueError("no such style")
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", look.get("accent", "#000000")):
        raise ValueError("accent must be a colour like #d97757")
    for name, (low, high) in LOOK.items():
        if name in look and not (type(look[name]) is int and low <= look[name] <= high):
            raise ValueError(f"{name} must be a whole number from {low} to {high}")


def styled(style, look):
    if "accent" in look:
        # A field can use the accent as its background, so every use of the old colour is swapped.
        style = json.loads(json.dumps(style).replace(style["colors"]["accent"], look["accent"]))
    captions, motion = dict(style["captions"]), dict(style["motion"])
    captions.update({k: look[k] for k in ("size", "words") if k in look})
    if "y" in look:
        captions["y"] = {**captions["y"], "face": look["y"]}
    # One caption line is 1.12 times the text size plus 24 px of padding.
    captions["y"] = {k: min(y, int(SAFE - captions["size"] * 1.12 - 24)) for k, y in captions["y"].items()}
    if "snap" in look:
        motion["stiffness"] = look["snap"]
    return {**style, "captions": captions, "motion": motion}


def jobs(project, board, beats, problems):
    style_file = ROOT / "styles" / f"{board.get('style', 'clay')}.json"
    style = load(style_file)
    if style is None:
        problems.append(f"no style file {style_file.name} in styles/")
        return []
    style = styled(style, board.get("look") or {})
    footage = load(project / "media" / "source.json")
    source, planned = footage["id"], footage.get("plan", False)
    faces = load(project / "media" / "face.json") or {}
    boxes = faces.get("boxes") if faces.get("id") == source else None
    matte = (ROOT / "editor" / "person.py").read_text(encoding="utf-8")
    shared = b"".join(p.read_bytes() for p in sorted((ENGINE / "src" / "editor").glob("*.ts*")))
    out = []
    for beat, checklist in zip(beats, progress(board, beats)):
        visual, extra = beat.get("visual"), []
        if visual:
            code = ENGINE / "src" / "visuals" / f"{visual.get('type')}.tsx"
            if not re.fullmatch(r"[\w-]+", visual.get("type") or "") or not code.exists():
                problems.append(f"{beat['id']}: no visual called {visual.get('type')}")
                continue
            extra.append(code.read_text(encoding="utf-8"))
            src = (visual.get("props") or {}).get("src")
            if src:
                asset = (project / src).resolve()
                if not asset.is_relative_to(project.resolve()) or not asset.is_file():
                    problems.append(f"{beat['id']}: missing footage {src}")
                    continue
                extra.append(file_hash(asset))
            for name in [(visual.get("props") or {}).get("prop"), *(r.get("prop") for r in (visual.get("props") or {}).get("rows", []))]:
                art = ENGINE / "public" / "props" / f"{name}.webp"
                if name and (not re.fullmatch(r"[\w-]+", name) or not art.exists()):
                    problems.append(f"{beat['id']}: no prop called {name}")
                elif name:
                    extra.append(file_hash(art))
        if beat.get("field") and style.get("fields") and beat["field"] not in style["fields"]:
            problems.append(f"{beat['id']}: this style has no field called {beat['field']}")
        for s in beat["sfx"]:
            wav = ENGINE / "public" / "sfx" / f"{s['name']}.wav"
            if not re.fullmatch(r"[\w-]+", s["name"]) or not wav.exists():
                problems.append(f"{beat['id']}: no sound called {s['name']}")
                break
            extra.append(file_hash(wav))
        else:
            aim, face = framing(beat, boxes, style["captions"]["y"]["face"]) if beat["layout"] != "full" else (None, [])
            person = beat.get("person")
            if person:
                extra.append(matte)
            props = {
                "frames": beat["frames"], "clips": beat["clips"], "words": beat["words"], "layout": beat["layout"],
                "field": beat.get("field"), "captions": beat.get("captions", True),
                "zoom": beat.get("zoom", 1.0), "title": beat.get("title", ""), "visual": visual, "sfx": beat["sfx"],
                "aim": aim, "track": beat.get("track"), "faces": face if beat.get("track") else [],
                "person": person, "cutout": digest(source, matte) if person and not planned else None, "checklist": checklist, "clock": beat["from"] if board.get("stopwatch") else None, "style": style,
            }
            out.append({"id": beat["id"], "key": digest(source, shared, props, extra), "frames": beat["frames"], "props": props})
    return out
