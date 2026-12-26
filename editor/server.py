import json
import mimetypes
import re
import shutil
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

from .board import check_look
from .cut import check_cut
from .project import ENGINE, FPS, ROOT, load, save
from .state import build

PLAYER = Path(__file__).with_name("player.html")
PREVIEW = ENGINE / ".preview" / "preview.js"
building = threading.Lock()


def engine_time():
    files = [ENGINE / "preview.mjs", *(p for d in ("editor", "visuals", "live") for p in (ENGINE / "src" / d).iterdir())]
    # Folder times are included so that removing a visual also counts as a change.
    return max(p.stat().st_mtime_ns for p in [*files, ENGINE / "src" / "visuals"])


def preview_script():
    with building:
        if not PREVIEW.exists() or PREVIEW.stat().st_mtime_ns < engine_time():
            PREVIEW.parent.mkdir(exist_ok=True)
            r = subprocess.run([shutil.which("node") or "node", str(ENGINE / "preview.mjs"), str(PREVIEW)], cwd=ENGINE,
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            if r.returncode:
                raise RuntimeError(r.stderr.strip()[-1500:])
        return PREVIEW.read_bytes()


def snapshot(project):
    source = load(project / "media" / "source.json")
    tl, beats, jobs, problems = build(project)
    keys = {j["id"]: j["key"] for j in jobs}
    board = load(project / "board.json", {"beats": []})
    placed = {b["id"]: b for b in beats}
    final = project / "out" / "final.mp4"
    rendered = load(project / "out" / "final.json") if final.exists() else None
    style = jobs[0]["props"]["style"] if jobs else None
    return {
        "name": project.name, "fps": FPS, "frames": source["frames"], "peaks": source["peaks"],
        "words": load(project / "words.json"), "cut": load(project / "cut.json"), "length": tl["frames"],
        "problems": problems, "notes": load(project / "notes.json", []),
        "engine": str(engine_time()),
        "jobs": [{"id": j["id"], "from": placed[j["id"]]["from"], "frames": j["frames"], "props": j["props"]} for j in jobs],
        "look": style and {
            "style": board.get("style", "clay"), "accent": style["colors"]["accent"], "size": style["captions"]["size"],
            "words": style["captions"]["words"], "y": style["captions"]["y"]["face"], "snap": style["motion"]["stiffness"],
        },
        "adjusted": board.get("look") or {},
        "styles": sorted(p.stem for p in (ROOT / "styles").glob("*.json")),
        "final": final.stat().st_mtime_ns if final.exists() else None,
        "beats": [
            {"id": b.get("id"), "layout": b.get("layout"), "motion": b.get("motion", ""), "missing": b.get("missing", ""),
             "visual": (b.get("visual") or {}).get("type", ""),
             **{k: placed[b["id"]][k] for k in ("from", "frames") if b.get("id") in placed},
             "line": " ".join(w["w"] for w in placed[b["id"]]["words"]) if b.get("id") in placed else "",
             "stale": rendered is not None and rendered.get(b.get("id")) != keys.get(b.get("id")),
             "still": still_url(project, b.get("id"), keys.get(b.get("id")))}
            for b in board["beats"]
        ],
    }


def still_url(project, beat, key):
    name = f"{beat}-{key}.jpg"
    return f"/media/build/still/{name}" if key and (project / "build" / "still" / name).exists() else None


def make_server(project, port=0):
    root = project.resolve()
    writing = threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *args):
            pass

        def allowed(self):
            # Stops other websites from reaching this server through DNS rebinding or cross-site posts.
            hosts = {f"127.0.0.1:{self.server.server_port}", f"localhost:{self.server.server_port}"}
            origin = self.headers.get("Origin")
            local = self.headers.get("Host") in hosts
            if self.command == "POST":
                local = local and self.headers.get("Content-Type") == "application/json"
                local = local and (origin is None or urlsplit(origin).netloc in hosts)
            if not local:
                # An unread body would be parsed as the next request on this connection.
                self.rfile.read(min(int(self.headers.get("Content-Length") or 0), 1 << 20))
                self.close_connection = True
                self.reply(403, {"error": "forbidden"})
            return local

        def reply(self, code, data, kind="application/json"):
            body = data if isinstance(data, bytes) else json.dumps(data).encode()
            self.send_response(code)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)

        def do_GET(self):
            if not self.allowed():
                return
            path = unquote(urlsplit(self.path).path)
            if path == "/":
                self.reply(200, PLAYER.read_bytes(), "text/html; charset=utf-8")
            elif path == "/api/state":
                self.reply(200, snapshot(project))
            elif path.startswith("/media/"):
                self.media(root, path[len("/media/"):])
            elif path.startswith("/engine/"):
                self.media((ENGINE / "public").resolve(), path[len("/engine/"):])
            elif path == "/preview.js":
                try:
                    self.reply(200, preview_script(), "text/javascript; charset=utf-8")
                except (RuntimeError, OSError) as e:
                    self.reply(500, {"error": str(e)})
            else:
                self.reply(404, {"error": "not found"})

        do_HEAD = do_GET

        def media(self, folder, path):
            file = (folder / path).resolve()
            if not file.is_relative_to(folder) or not file.is_file():
                return self.reply(404, {"error": "not found"})
            size = file.stat().st_size
            start, end, code = 0, size - 1, 200
            m = re.fullmatch(r"bytes=(\d*)-(\d*)", self.headers.get("Range", ""))
            if m and any(m.groups()):
                code = 206
                if m[1]:
                    start, end = int(m[1]), min(int(m[2] or size - 1), size - 1)
                else:
                    start = max(0, size - int(m[2]))
                if start > end:
                    self.send_response(416)
                    self.send_header("Content-Range", f"bytes */{size}")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
            self.send_response(code)
            self.send_header("Content-Type", mimetypes.guess_type(file.name)[0] or "application/octet-stream")
            self.send_header("Content-Length", str(end - start + 1))
            self.send_header("Accept-Ranges", "bytes")
            if code == 206:
                self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
            self.end_headers()
            if self.command == "HEAD":
                return
            try:
                with file.open("rb") as f:
                    f.seek(start)
                    left = end - start + 1
                    while left and (chunk := f.read(min(left, 1 << 18))):
                        self.wfile.write(chunk)
                        left -= len(chunk)
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                self.close_connection = True

        def do_POST(self):
            if not self.allowed():
                return
            try:
                data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
                if self.path == "/api/cut":
                    check_cut(data, load(project / "media" / "source.json")["frames"])
                    with writing:
                        save(project / "cut.json", data)
                elif self.path == "/api/look":
                    check_look(data)
                    with writing:
                        board = load(project / "board.json")
                        board["style"] = data.pop("style", board.get("style", "clay"))
                        board["look"] = data
                        save(project / "board.json", board)
                elif self.path == "/api/notes":
                    notes = [{"view": str(n["view"]), "t": float(n["t"]), "beat": str(n.get("beat") or ""), "text": str(n["text"]),
                              "done": bool(n.get("done")), "at": n.get("at") or time.strftime("%Y-%m-%d %H:%M")} for n in data]
                    with writing:
                        save(project / "notes.json", notes)
                else:
                    return self.reply(404, {"error": "not found"})
            except (ValueError, KeyError, TypeError, AttributeError) as e:
                return self.reply(400, {"error": str(e)})
            self.reply(200, snapshot(project))

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)
