import argparse
import webbrowser

from .board import draft
from .cloud import fetch, send
from .cut import autocut, tighten
from .media import ingest, read_wav, transcribe
from .person import track
from .plan import is_plan, make_plan
from .project import FPS, load, open_project, save
from .render import join, run_engine
from .server import make_server
from .state import build


def need(project, *names):
    for name in names:
        if not (project / name).exists():
            raise SystemExit(f"{project.name} has no {name} yet; run the earlier step first")


def cmd_new(project, args):
    for d in ("raw", "references", "broll"):
        (project / d).mkdir(parents=True, exist_ok=True)
    print(f"put footage in {project / 'raw'}")


def cmd_plan(project, args):
    if (project / "cut.json").exists() and not is_plan(project):
        raise SystemExit(f"{project.name} already holds real footage")
    words, frames = make_plan(project)
    print(f"{words} words, about {frames / FPS:.1f} s")
    cmd_board(project, args)


def cmd_cut(project, args):
    if (project / "cut.json").exists() and not args.force and not is_plan(project):
        raise SystemExit("cut.json already exists and may hold your trims; pass --force to start over")
    need(project, "raw")
    frames = ingest(project)
    track(project)
    words = transcribe(project, args.model, args.prompt)
    if not words:
        raise SystemExit("no speech found in the footage")
    speech = read_wav(project / "media" / "speech.wav")
    words = tighten(words, *speech)
    save(project / "words.json", words)
    segs = autocut(words, *speech, frames)
    save(project / "cut.json", segs)
    kept = sum(s["end"] - s["start"] for s in segs if s["keep"])
    print(f"{frames / FPS:.1f} s of footage, {kept / FPS:.1f} s kept")
    for s in segs:
        text = " ".join(w["w"] for w in words if s["start"] <= (w["s"] + w["e"]) / 2 * FPS < s["end"])
        print(f"{s['id']} {'keep' if s['keep'] else 'DROP ' + s['reason']:12} {text}")


def cmd_board(project, args):
    need(project, "cut.json")
    if not (project / "board.json").exists() or args.force:
        tl, *_ = build(project)
        save(project / "board.json", draft(tl))
    tl, beats, jobs, problems = build(project)
    print(f"{tl['frames'] / FPS:.1f} s, {len(beats)} beats")
    for b in beats:
        print(f"{b['from'] / FPS:6.2f} {b['frames'] / FPS:5.2f} s  {b['id']:28} {b['layout']:5} {' '.join(w['w'] for w in b['words'])}")
    report(problems)


def cmd_stills(project, args):
    need(project, "cut.json", "board.json")
    track(project)
    _, _, jobs, problems = build(project)
    report(problems)
    made, _ = run_engine(project, jobs, "still")
    print(f"{len(made)} new stills, {len(jobs) - len(made)} reused")


def cmd_render(project, args):
    need(project, "cut.json", "board.json")
    track(project)
    _, _, jobs, problems = build(project)
    report(problems)
    if problems and not args.force:
        raise SystemExit("fix the problems above, or pass --force to render without them")
    made, clips = run_engine(project, jobs, "clip")
    print(f"rendered {', '.join(made) or 'nothing'}; reused {len(jobs) - len(made)}")
    print(join(project, jobs, clips))


def cmd_play(project, args):
    need(project, "cut.json")
    server = make_server(project, args.port)
    url = f"http://127.0.0.1:{server.server_port}/"
    print(f"player at {url}  (Ctrl+C stops it)", flush=True)
    if not args.no_open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


def cmd_notes(project, args):
    for n in load(project / "notes.json", []):
        if not n["done"]:
            print(f"[{n['view']} {n['t']:.2f}s {n['beat']}] {n['text']}")


def cmd_cloud(project, args):
    if args.step != "cut":
        need(project, "cut.json", "board.json")
        *_, problems = build(project)
        report(problems)
        if problems and not args.force:
            raise SystemExit("fix the problems above, or pass --force to send without them")
    send(project, args.step, args.force)


def cmd_pull(project, args):
    fetch(project, args.force)


def report(problems):
    for p in problems:
        print(f"PROBLEM {p}")


def main():
    parser = argparse.ArgumentParser(prog="python -m editor")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name, fn in [("new", cmd_new), ("plan", cmd_plan), ("cut", cmd_cut), ("play", cmd_play), ("board", cmd_board),
                     ("stills", cmd_stills), ("render", cmd_render), ("notes", cmd_notes),
                     ("cloud", cmd_cloud), ("pull", cmd_pull)]:
        p = sub.add_parser(name)
        p.add_argument("project")
        p.set_defaults(fn=fn, force=False)
        if name in ("cut", "board", "render", "cloud", "pull"):
            p.add_argument("--force", action="store_true")
        if name == "cut":
            p.add_argument("--model", default="small")
            p.add_argument("--prompt", default="Claude, Claude Code, Anthropic, MCP, AI agents.")
        if name == "cloud":
            p.add_argument("step", choices=["cut", "stills", "render"])
        if name == "play":
            p.add_argument("--port", type=int, default=8790)
            p.add_argument("--no-open", action="store_true")
    args = parser.parse_args()
    args.fn(open_project(args.project), args)


main()
