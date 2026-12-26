import io
import json
import sys
import threading
import urllib.error
import urllib.request
import zipfile

import numpy as np
import pytest

from editor.board import digest, draft, progress, resolve, styled
from editor.cloud import pack, unpack
from editor.cut import autocut, check_cut, loud_frames, reach, tighten, timeline, unheard
from editor.person import fill, framing
from editor.plan import guess_words, is_plan, make_plan
from editor.project import ROOT, load
from editor.render import supervise
from editor.server import make_server


def words(text, start=0.0, each=0.3, gap=0.05):
    out = []
    for w in text.split():
        out.append({"w": w, "s": round(start, 3), "e": round(start + each - gap, 3)})
        start += each
    return out


def quiet(seconds):
    return np.zeros(int(seconds * 16000), np.float32), 16000


def cut(ws, seconds=30):
    return autocut(ws, *quiet(seconds), seconds * 30)


def test_autocut_drops_silence_and_earlier_takes_but_keeps_them_restorable():
    ws = words("so I built a bot that", 1) + words("so I built a bot that writes openers.", 5) + words("um", 9) + words("It works.", 11)
    segs = cut(ws)
    assert [(s["keep"], s["reason"]) for s in segs] == [(False, "retake"), (True, ""), (False, "filler"), (True, "")]
    assert segs[0]["end"] < segs[1]["start"]
    check_cut(segs, 900)


def test_autocut_keeps_lines_that_only_start_alike():
    ws = words("Claude reads your files.", 1) + words("Claude writes the code.", 4) + words("now it can see", 7) + words("now it can tap buttons for you", 10)
    assert all(s["keep"] for s in cut(ws))
    assert all(s["keep"] for s in cut(words("one two", 1) + words("one two three", 3)))


@pytest.mark.parametrize("bad", [
    [{"id": "a", "start": 5, "end": 5, "keep": True}],
    [{"id": "a", "start": 0, "end": 9, "keep": True}, {"id": "b", "start": 8, "end": 20, "keep": True}],
    [{"id": "a", "start": 0, "end": 9, "keep": True}, {"id": "a", "start": 9, "end": 20, "keep": True}],
    [{"id": "a", "start": 0, "end": 101, "keep": True}],
    [{"id": "a", "start": 0.5, "end": 9, "keep": True}],
])
def test_check_cut_rejects_broken_edits(bad):
    with pytest.raises(ValueError):
        check_cut(bad, 100)


def speech(*spans, seconds=6):
    x = np.random.default_rng(1).normal(0, 0.0005, seconds * 16000).astype(np.float32)
    for a, b in spans:
        x[int(a * 16000) : int(b * 16000)] += 0.3 * np.sin(np.arange(int(b * 16000) - int(a * 16000)) / 8)
    return x, 16000


def test_words_stretched_over_a_pause_are_pulled_back_to_their_sound():
    audio = speech((1.0, 1.4), (3.0, 3.5))
    out = tighten([{"w": "is", "s": 1.0, "e": 2.9}, {"w": "My", "s": 1.5, "e": 3.4}], *audio)
    assert out[0]["e"] == pytest.approx(1.4, abs=0.03)
    assert out[1]["s"] == pytest.approx(3.0, abs=0.03)


def test_a_skipped_sentence_is_found_and_listed():
    audio = speech((1.0, 1.4), (2.5, 4.0), (5.0, 5.2))
    ws = [{"w": "Hello.", "s": 1.0, "e": 1.4}]
    assert unheard(ws, *audio) == [(pytest.approx(2.5, abs=0.03), pytest.approx(5.2, abs=0.03))]
    segs = autocut(ws, *audio, 180)
    assert [(s["keep"], s["reason"]) for s in segs] == [(True, ""), (False, "sound, no words")]
    check_cut(segs, 180)


def test_edges_follow_the_sound_both_ways_but_stop_at_neighbours():
    loud = loud_frames(*speech((1.0, 2.0)))
    assert reach(loud, 1.15, -1, 0) == pytest.approx(1.0, abs=0.03)
    assert reach(loud, 1.15, -1, 1.1) == pytest.approx(1.1, abs=0.02)
    assert reach(loud, 1.85, 1, 6) == pytest.approx(2.0, abs=0.03)
    assert reach(loud, 1.85, 1, 1.9) == pytest.approx(1.9, abs=0.02)


def seg(i, a, b, keep=True):
    return {"id": i, "start": a, "end": b, "keep": keep, "reason": ""}


def test_timeline_maps_words_onto_the_cut():
    ws = words("one two", 1) + words("gone", 3) + words("three", 5)
    tl = timeline([seg("a", 30, 50), seg("b", 90, 100, False), seg("c", 150, 160)], ws)
    assert tl["frames"] == 30
    assert [w["w"] for w in tl["words"]] == ["one", "two", "three"]
    assert tl["words"][2]["s"] == round(20 / 30, 3)


def test_script_fixes_misheard_words_but_not_adlibs():
    ws = words("I asked cloud to write the whole opener for me today")
    segs = [seg("a", 0, 120)]
    script = "I asked Claude to write the whole opener for me today".split()
    assert timeline(segs, ws, script)["words"][2] == {"w": "Claude", "s": 0.6, "e": 0.85}
    other = timeline(segs, ws, "something else entirely was planned here".split())
    assert other["words"][2]["w"] == "cloud" and other["warning"]


def sample():
    ws = words("The bot can see. But can it tap the screen? Now it writes the opener.", 0, 0.5)
    tl = timeline([seg("a", 0, 60), seg("b", 60, 240)], ws)
    board = {"beats": [
        {"id": "see", "anchor": "The bot", "layout": "face", "ticks": 1},
        {"id": "tap", "anchor": "But can", "layout": "mix", "visual": {"type": "slam", "props": {}, "cues": ["screen"]}},
        {"id": "write", "anchor": "Now it writes", "layout": "face", "sfx": [{"name": "pop", "on": "opener"}], "ticks": 2},
    ], "checklist": ["See", "Write"]}
    return ws, tl, board


def test_beats_cover_every_frame_once():
    _, tl, board = sample()
    beats, problems = resolve(board, tl)
    assert not problems
    assert [b["from"] for b in beats] == [0, 60, 150]
    assert sum(b["frames"] for b in beats) == tl["frames"]
    for b in beats:
        assert sum(c["frames"] for c in b["clips"]) == b["frames"]
    assert beats[1]["visual"]["cues"] == [75]
    assert [(p["before"], p["after"]) for p in progress(board, beats)] == [(0, 1), (1, 1), (1, 2)]


def test_trim_moves_beats_and_changes_only_the_touched_one():
    ws, tl, board = sample()
    before, _ = resolve(board, tl)
    trimmed = timeline([seg("a", 0, 55), seg("b", 60, 240)], ws)
    after, problems = resolve(board, trimmed)
    assert not problems
    keys = lambda beats: [digest({k: b[k] for k in ("frames", "clips", "words")}) for b in beats]
    same = [a == b for a, b in zip(keys(before), keys(after))]
    assert same == [False, True, True]


def test_lost_anchor_and_cue_are_reported():
    ws, _, board = sample()
    beats, problems = resolve(board, timeline([seg("a", 0, 60)], ws))
    assert len(beats) == 1 and len(problems) == 2
    board["beats"][1]["visual"]["cues"] = ["banana"]
    _, tl, _ = sample()
    assert "banana" in resolve(board, tl)[1][0]


def test_draft_resolves_even_with_repeated_openings():
    ws = words("Now it works for me. Now it works for you. Now it works for me again.", 0, 0.5)
    tl = timeline([seg("a", 0, 300)], ws)
    beats, problems = resolve(draft(tl), tl)
    assert not problems and sum(b["frames"] for b in beats) == 300


@pytest.fixture
def server(tmp_path):
    project = tmp_path / "demo"
    (project / "media").mkdir(parents=True)
    ws, tl, board = sample()
    for name, data in [("words.json", ws), ("cut.json", [seg("a", 0, 60), seg("b", 60, 240)]), ("media/source.json", {"frames": 240, "peaks": []})]:
        (project / name).write_text(json.dumps(data))
    (project / "media" / "x.bin").write_bytes(bytes(range(100)))
    (tmp_path / "secret.txt").write_text("secret")
    srv = make_server(project)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield project, f"http://127.0.0.1:{srv.server_port}"
    srv.shutdown()
    srv.server_close()


def call(url, data=None, **headers):
    body = None if data is None else json.dumps(data).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, body, headers), timeout=10) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def test_server_saves_valid_cuts_and_refuses_bad_ones(server):
    project, url = server
    js = {"Content-Type": "application/json"}
    assert call(url + "/api/state")[0] == 200
    assert call(url + "/api/cut", [seg("a", 0, 50)], **js)[0] == 200
    assert json.loads((project / "cut.json").read_text())[0]["end"] == 50
    assert call(url + "/api/cut", [seg("a", 0, 5000)], **js)[0] == 400
    assert call(url + "/api/cut", {"no": 1}, **js)[0] == 400
    assert json.loads((project / "cut.json").read_text())[0]["end"] == 50


def test_look_is_saved_per_reel_and_checked(server):
    project, url = server
    js = {"Content-Type": "application/json"}
    (project / "media" / "source.json").write_text(json.dumps({"id": "x", "frames": 240, "peaks": []}))
    (project / "board.json").write_text(json.dumps({"style": "clay", "beats": [{"id": "see", "anchor": "The bot", "layout": "face"}]}))
    shared = (ROOT / "styles" / "clay.json").read_bytes()
    code, body = call(url + "/api/look", {"size": 80, "style": "poster"}, **js)
    state = json.loads(body)
    assert code == 200 and state["look"]["size"] == 80 and state["look"]["style"] == "poster"
    assert json.loads((project / "board.json").read_text())["beats"][0]["id"] == "see"
    for bad in ({"size": 900}, {"size": "80"}, {"accent": "red"}, {"style": "../x"}, {"other": 1}, []):
        assert call(url + "/api/look", bad, **js)[0] == 400
    assert (ROOT / "styles" / "clay.json").read_bytes() == shared


def test_accent_reaches_the_fields():
    style = styled(load(ROOT / "styles" / "poster.json"), {"accent": "#00AA55"})
    assert style["fields"]["accent"]["ink"] == style["fields"]["paper"]["accent"] == style["colors"]["accent"] == "#00AA55"


def test_server_ranges_and_guards(server):
    _, url = server
    js = {"Content-Type": "application/json"}
    assert call(url + "/media/media/x.bin", Range="bytes=10-19") == (206, bytes(range(10, 20)))
    assert call(url + "/media/media/x.bin", Range="bytes=-5") == (206, bytes(range(95, 100)))
    assert call(url + "/media/media/x.bin", Range="bytes=500-")[0] == 416
    assert call(url + "/media/..%2Fsecret.txt")[0] == 404
    assert call(url + "/engine/sfx/boom.wav", Range="bytes=0-3") == (206, b"RIFF")
    assert call(url + "/engine/..%2Fpackage.json")[0] == 404
    assert call(url + "/api/state", Host="evil.example")[0] == 403
    assert call(url + "/api/cut", [], Origin="https://evil.example", **js)[0] == 403
    assert call(url + "/api/cut", [], **{"Content-Type": "text/plain"})[0] == 403


def test_render_resumes_after_a_crash_and_a_hang(tmp_path):
    script = tmp_path / "fake.py"
    script.write_text(
        "import sys, time\nfrom pathlib import Path\n"
        "todo = [p for p in map(Path, 'abc') if not p.exists()]\n"
        "todo[0].touch()\n"
        "if len(todo) == 3: sys.exit(1)\n"
        "if len(todo) == 2: time.sleep(60)\n"
    )
    supervise([sys.executable, str(script)], tmp_path, lambda: sum(not (tmp_path / n).exists() for n in "abc"), silence=2)


def test_render_gives_up_when_nothing_moves(tmp_path):
    with pytest.raises(SystemExit, match="2 times in a row"):
        supervise([sys.executable, "-c", "raise SystemExit(1)"], tmp_path, lambda: 1, tries=2)


def zipped(**files):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        for name, text in files.items():
            z.writestr(name, text)
    return data.getvalue()


def test_cloud_bundle_and_results(tmp_path):
    for name in ("raw/a.mp4", "broll/b.png", "cut.json", "notes.json"):
        (tmp_path / name).parent.mkdir(exist_ok=True)
        (tmp_path / name).write_text("mine")
    assert zipfile.ZipFile(io.BytesIO(pack(tmp_path, "render"))).namelist() == ["cut.json", "broll/b.png"]
    assert zipfile.ZipFile(io.BytesIO(pack(tmp_path, "cut"))).namelist() == []
    with pytest.raises(SystemExit, match="trims"):
        unpack(tmp_path, zipped(**{"cut.json": "new"}), "cut", False)
    assert (tmp_path / "cut.json").read_text() == "mine"
    with pytest.raises(SystemExit, match="unexpected"):
        unpack(tmp_path, zipped(**{"cut.json": "new"}), "render", True)
    unpack(tmp_path, zipped(**{"out/final.mp4": "video"}), "render", False)
    assert (tmp_path / "out" / "final.mp4").read_text() == "video"


@pytest.mark.parametrize("reel", [p.parent.name for p in (ROOT / "reels").glob("*/board.json")])
def test_reel_boards_match_their_scripts(reel):
    ws = guess_words((ROOT / "reels" / reel / "script.txt").read_text(encoding="utf-8"))
    assert all(a["s"] < a["e"] <= b["s"] for a, b in zip(ws, ws[1:]))
    frames = round((ws[-1]["e"] + 0.4) * 30)
    beats, problems = resolve(load(ROOT / "reels" / reel / "board.json"), {"words": ws, "clips": [{"from": 0, "frames": frames, "src": 0}], "frames": frames})
    assert not problems
    assert sum(b["frames"] for b in beats) == frames


def test_planning_again_keeps_the_look(tmp_path, monkeypatch):
    monkeypatch.setattr("editor.plan.ffmpeg", lambda *a: a[-1].write_bytes(b"x"))
    project = tmp_path / "04-stack"
    make_plan(project)
    board = load(project / "board.json")
    (project / "board.json").write_text(json.dumps({**board, "style": "clay", "look": {"size": 80}}))
    make_plan(project)
    again = load(project / "board.json")
    assert is_plan(project) and again["beats"] == board["beats"]
    assert (again["style"], again["look"]) == ("clay", {"size": 80})


def shown(aim, x, y, extra=1.0):
    return [aim["to"][k] + (v - aim["from"][k]) * aim["scale"] * extra for k, v in enumerate((x, y))]


@pytest.mark.parametrize("face", [[300, 950, 460, 460, 600], [60, 900, 420, 480, 500], [380, 500, 300, 300, 260], [250, 1000, 600, 560, 520]])
@pytest.mark.parametrize("layout", ["face", "mix"])
def test_framing_keeps_the_chin_clear_and_the_frame_full(face, layout):
    beat = {"layout": layout, "zoom": 1.0, "clips": [{"from": 0, "src": 30, "frames": 60}]}
    aim, faces = framing(beat, [face] * 40, 1440)
    x, y, w, h, _ = face
    left, top, right, bottom = (0, 0, 1080, 1920) if layout == "face" else (200, 640, 880, 1460)
    a, b = shown(aim, 0, 0), shown(aim, 1080, 1920)
    assert a[0] <= left + 1 and a[1] <= top + 1 and b[0] >= right - 1 and b[1] >= bottom - 1
    if layout == "face" and y + h < 1550:
        assert shown(aim, x, y + h)[1] <= 1440 - 11
    assert len(faces) == 20 and faces[0] == face[:4]


def test_words_behind_the_head_clear_the_tighter_shot_after_a_jump_cut():
    clip = {"from": 0, "src": 30, "frames": 30}
    one = {"layout": "face", "clips": [clip]}
    two = {"layout": "face", "clips": [clip, {"from": 30, "src": 90, "frames": 30}]}
    boxes = [[300, 950, 460, 460, 750]] * 40
    assert framing(two, boxes, 1440)[0]["head"] < framing(one, boxes, 1440)[0]["head"] - 100


def test_captions_end_above_instagrams_own_text():
    for name in ("clay", "poster"):
        for look in ({}, {"size": 90, "y": 1400}, {"size": 44}):
            c = styled(load(ROOT / "styles" / f"{name}.json"), look)["captions"]
            assert all(y + c["size"] * 1.12 + 24 <= 1500 for y in c["y"].values())


def test_faces_missed_by_the_detector_are_filled():
    assert fill([None, None]) == []
    assert fill([None, [10, 10, 10, 10], None, [30, 30, 30, 30]])[2] == [20, 20, 20, 20]
