import json
import os
import queue
import shutil
import signal
import subprocess
import threading
from pathlib import Path

from .board import digest
from .media import ffmpeg, probe
from .person import cut_out
from .project import ENGINE, FPS, save
from .server import make_server


def engine_key():
    files = [p for d in ("src/editor", "src/visuals", "public") for p in sorted((ENGINE / d).rglob("*")) if p.is_file()]
    return digest(*[str(p.relative_to(ENGINE)).encode() + p.read_bytes() for p in files])


def attempt(cmd, cwd, silence):
    group = {} if os.name == "nt" else {"start_new_session": True}
    proc = subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, encoding="utf-8", errors="replace", **group)
    lines, log = queue.Queue(), []
    threading.Thread(target=lambda: [lines.put(x) for x in [*iter(proc.stdout.readline, ""), None]], daemon=True).start()
    try:
        while (line := lines.get(timeout=silence)) is not None:
            if not line.startswith("alive "):
                log.append(line)
                if line[:1].isdigit():
                    print(line, end="", flush=True)
        return proc.wait() == 0, "".join(log)
    except queue.Empty:
        return False, "".join(log) + f"no sign of life for {silence} s\n"
    finally:
        if proc.poll() is None:
            if os.name == "nt":
                subprocess.run(["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True)
            else:
                os.killpg(proc.pid, signal.SIGKILL)
            proc.wait()


def supervise(cmd, cwd, missing, silence=90, tries=5):
    # Chrome and Remotion talk over local sockets, and some antivirus filters drop a few percent of those.
    # Finished beats stay on disk, so a crashed or stuck run is restarted and only does what is left.
    failed, left = 0, missing()
    while left:
        ok, log = attempt(cmd, cwd, silence)
        now = missing()
        failed = 0 if now < left else failed + 1
        left = now
        if ok and left:
            raise SystemExit(f"the renderer finished without {left} of the beats\n{log[-1500:]}")
        if left and failed >= tries:
            raise SystemExit(f"rendering failed {tries} times in a row:\n{log[-3000:]}")
        if left:
            print("renderer stopped early, resuming", flush=True)


def run_engine(project, jobs, kind):
    ext = "jpg" if kind == "still" else "mkv"
    folder = project / "build" / kind
    folder.mkdir(parents=True, exist_ok=True)
    todo = [j for j in jobs if not (folder / f"{j['id']}-{j['key']}.{ext}").exists()]
    if todo:
        cut_out(project, todo, kind)
        server = make_server(project)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            spec = {
                "kind": kind, "bundleKey": engine_key(), "media": f"http://127.0.0.1:{server.server_port}/media/",
                "jobs": [{"id": j["id"], "props": j["props"], "out": str(folder / f"{j['id']}-{j['key']}.{ext}")} for j in todo],
            }
            path = project / "build" / f"{kind}-jobs.json"
            path.write_text(json.dumps(spec), encoding="utf-8")
            supervise([shutil.which("node") or "node", str(ENGINE / "render.mjs"), str(path)], ENGINE,
                      lambda: sum(not Path(j["out"]).exists() for j in spec["jobs"]))
        finally:
            server.shutdown()
            server.server_close()
    wanted = {f"{j['id']}-{j['key']}.{ext}" for j in jobs}
    for old in folder.iterdir():
        if old.name not in wanted:
            old.unlink()
    return [j["id"] for j in todo], [folder / f"{j['id']}-{j['key']}.{ext}" for j in jobs]


def join(project, jobs, clips):
    if not jobs:
        raise SystemExit("no beats to render")
    for job, clip in zip(jobs, clips):
        got = int(probe(clip, "stream=nb_read_packets", "-select_streams", "v", "-count_packets")["streams"][0]["nb_read_packets"])
        if got != job["frames"]:
            raise SystemExit(f"{job['id']} rendered {got} frames, expected {job['frames']}")
    listing = project / "build" / "clips.txt"
    listing.write_text("".join(f"file '{c.relative_to(project / 'build').as_posix()}'\n" for c in clips), encoding="utf-8")
    out = project / "out" / "final.mp4"
    out.parent.mkdir(exist_ok=True)
    tmp = out.with_name("final.tmp.mp4")
    ffmpeg("-f", "concat", "-safe", "0", "-i", listing, "-c:v", "copy", "-af", "alimiter=limit=0.89:level=false",
           "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", tmp)
    check_sync(tmp, sum(j["frames"] for j in jobs))
    tmp.replace(out)
    save(out.with_suffix(".json"), {j["id"]: j["key"] for j in jobs})
    return out


def check_sync(path, frames):
    streams = probe(path, "stream=codec_type,duration,start_time")["streams"]
    for s in streams:
        off = float(s["duration"]) + float(s["start_time"]) - frames / FPS
        if abs(off) > 2 / FPS:
            raise SystemExit(f"{s['codec_type']} track is {off:+.3f} s away from the cut")
