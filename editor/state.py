from .board import jobs, resolve
from .cut import timeline
from .project import load


def build(project):
    segs, words, board = (load(project / f) for f in ("cut.json", "words.json", "board.json"))
    script = project / "script.txt"
    tl = timeline(segs, words, script.read_text(encoding="utf-8").split() if script.exists() else None)
    problems = [tl["warning"]] if tl["warning"] else []
    if not board:
        return tl, [], [], problems
    beats, found = resolve(board, tl)
    problems += found
    return tl, beats, jobs(project, board, beats, problems), problems
