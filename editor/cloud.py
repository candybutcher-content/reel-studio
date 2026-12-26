import io
import json
import os
import subprocess
import tempfile
import zipfile
from pathlib import Path

from .media import file_hash, raw_clips
from .plan import is_plan
from .project import ROOT, save
from .state import build

REPO = os.environ.get("REEL_FOOTAGE_REPO", "candybutcher-content/reel-footage")
CODE = ["editor", "engine", "styles", "tools", "pyproject.toml", "uv.lock"]
CUT_FILES = {"cut.json", "words.json", "media/preview.mp4", "media/source.json", "media/face.json"}


def run(*cmd):
    r = subprocess.run([str(c) for c in cmd], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise SystemExit(f"{' '.join(map(str, cmd[:3]))} failed: {r.stderr.strip()}")
    return r.stdout.strip()


def pack(project, step):
    files = [] if step == "cut" else [project / n for n in ("cut.json", "words.json", "board.json", "script.txt", "media/face.json")]
    files += [p for p in (project / "broll").rglob("*") if step != "cut"]
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        for p in files:
            if p.is_file():
                z.write(p, p.relative_to(project).as_posix())
    return data.getvalue()


def send(project, step, force):
    if step != "cut" and is_plan(project):
        raise SystemExit("this reel is not filmed yet; use the storyboard workflow in reel-studio")
    if step == "cut" and (project / "cut.json").exists() and not force and not is_plan(project):
        raise SystemExit("cut.json already exists and may hold your trims; pass --force to start over")
    if not json.loads(run("gh", "repo", "view", REPO, "--json", "isPrivate"))["isPrivate"]:
        raise SystemExit(f"{REPO} is public; footage is only sent to a private repo")
    if run("git", "status", "--porcelain", "--", *CODE) or not run("git", "branch", "-r", "--contains", "HEAD"):
        raise SystemExit("the cloud runs the pushed code: commit and push reel-studio first")
    name = project.name
    tags = json.loads(run("gh", "release", "list", "-R", REPO, "--limit", "200", "--json", "tagName"))
    if name not in [t["tagName"] for t in tags]:
        run("gh", "release", "create", name, "-R", REPO, "--title", name, "--notes", "Footage and results for this reel")
    if step == "cut":
        wanted = {f"raw-{i:02d}-{file_hash(p)}{p.suffix.lower()}": p for i, p in enumerate(raw_clips(project))}
        if not wanted:
            raise SystemExit(f"no footage in {project / 'raw'}")
        there = {a["name"] for a in json.loads(run("gh", "release", "view", name, "-R", REPO, "--json", "assets"))["assets"]}
        with tempfile.TemporaryDirectory(dir=project) as tmp:
            for asset, clip in wanted.items():
                if asset not in there:
                    print(f"uploading {clip.name}", flush=True)
                    link = Path(tmp) / asset
                    os.link(clip, link)
                    run("gh", "release", "upload", name, link, "-R", REPO)
        for old in there - set(wanted):
            if old.startswith("raw-"):
                run("gh", "release", "delete-asset", name, old, "-R", REPO, "--yes")
    with tempfile.TemporaryDirectory() as tmp:
        bundle = Path(tmp) / "project.zip"
        bundle.write_bytes(pack(project, step))
        run("gh", "release", "upload", name, bundle, "-R", REPO, "--clobber")
    run("gh", "workflow", "run", "reel.yml", "-R", REPO, "-f", f"project={name}", "-f", f"step={step}", "-f", f"ref={run('git', 'rev-parse', 'HEAD')}")
    if step == "render":
        # Kept here because the cloud sees other line endings and so computes other keys.
        save(project / "build" / "sent.json", {j["id"]: j["key"] for j in build(project)[2]})
    print(f"started {step} for {name}: https://github.com/{REPO}/actions")


def unpack(project, data, step, force):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names = z.namelist()
        if step == "cut" and (project / "cut.json").exists() and not force and not is_plan(project):
            raise SystemExit("cut.json already exists and may hold your trims; pass --force to replace it")
        allowed = {"cut": lambda n: n in CUT_FILES, "stills": lambda n: n.startswith("build/still/") or n == "media/face.json", "render": lambda n: n in ("out/final.mp4", "out/check.json", "media/face.json")}[step]
        root = project.resolve()
        for n in names:
            if not allowed(n) or not (root / n).resolve().is_relative_to(root):
                raise SystemExit(f"unexpected file in the result: {n}")
        z.extractall(project)
    return names


def fetch(project, force):
    runs = json.loads(run("gh", "run", "list", "-R", REPO, "--workflow", "reel.yml", "--limit", "50", "--json", "displayTitle,status,conclusion,url"))
    mine = [r for r in runs if r["displayTitle"].rsplit(" ", 1)[0] == project.name]
    if not mine:
        raise SystemExit(f"no cloud run for {project.name}")
    last = mine[0]
    if last["status"] != "completed" or last["conclusion"] != "success":
        raise SystemExit(f"{last['displayTitle']}: {last['conclusion'] or last['status']} {last['url']}")
    step = last["displayTitle"].rsplit(" ", 1)[1]
    with tempfile.TemporaryDirectory() as tmp:
        run("gh", "release", "download", project.name, "-R", REPO, "--pattern", f"result-{step}.zip", "--dir", tmp)
        names = unpack(project, (Path(tmp) / f"result-{step}.zip").read_bytes(), step, force)
    if step == "render" and (project / "build" / "sent.json").exists():
        (project / "build" / "sent.json").replace(project / "out" / "final.json")
    print(f"{step}: " + ", ".join(names))
    return names
