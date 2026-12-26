import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "engine"
FPS = 30
W, H = 1080, 1920
# Instagram draws its own text and buttons below this line (bottom 420 px).
SAFE = 1500


def open_project(name):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", name):
        raise SystemExit(f"bad project name {name!r}: use letters, digits, - and _")
    return ROOT / "projects" / name


def load(path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, path)


def norm(word):
    return re.sub(r"[^\w]", "", word.lower())
