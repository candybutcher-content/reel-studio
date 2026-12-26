"""Drives the player in a browser on the smoke project. Runs on GitHub Actions after tests/smoke.py."""
import json
import re
import threading
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

from editor.server import make_server

P = Path(__file__).resolve().parents[1] / "projects" / "smoke"
read = lambda name: json.loads((P / name).read_text(encoding="utf-8"))
original = (P / "cut.json").read_text(encoding="utf-8")
server = make_server(P)
threading.Thread(target=server.serve_forever, daemon=True).start()

with sync_playwright() as p:
    page = p.chromium.launch().new_page(viewport={"width": 1440, "height": 900})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(f"http://127.0.0.1:{server.server_port}/")
    saved = page.get_by_role("status").filter(has_text="kept of")
    expect(saved).to_be_visible()
    count = len(read("cut.json"))

    page.get_by_role("button", name="Restore").first.click()
    expect(saved).to_be_visible()
    page.wait_for_timeout(300)
    assert read("cut.json")[0]["keep"]
    page.locator("#undo").click()
    page.wait_for_timeout(500)
    assert not read("cut.json")[0]["keep"]

    handle = page.locator(".seg").nth(1).locator("i").last
    box, end = handle.bounding_box(), read("cut.json")[1]["end"]
    page.mouse.move(box["x"] + 5, box["y"] + 40)
    page.mouse.down()
    page.mouse.move(box["x"] - 15, box["y"] + 40, steps=4)
    page.mouse.up()
    page.wait_for_timeout(500)
    assert read("cut.json")[1]["end"] < end

    page.locator(".line").nth(2).click()
    page.wait_for_timeout(300)
    page.locator("#tape").click(position={"x": page.locator(".seg").nth(2).evaluate("e => e.offsetLeft + e.offsetWidth / 2"), "y": 90}, force=True)
    page.evaluate("video.currentTime = (S.cut[2].start + 20) / S.fps")
    page.wait_for_timeout(300)
    page.locator("#split").click()
    page.wait_for_timeout(500)
    assert len(read("cut.json")) == count + 1
    page.screenshot(path=P / "out" / "player-cut.png")
    (P / "cut.json").write_text(original, encoding="utf-8")

    page.reload()
    expect(saved).to_be_visible()
    page.get_by_role("tab", name="Storyboard").click()
    expect(page.locator(".beat img")).to_have_count(4)
    live = page.locator("#live")
    expect(live).to_be_visible()
    expect(page.locator("#rows .block")).to_have_text(["hook", "three", "blocked", "follow"])
    expect(page.locator("#rows .word").first).to_have_text(re.compile("^my$", re.I))
    page.locator("#rows .block").nth(2).click()
    page.wait_for_timeout(300)
    page.evaluate("seek(S.jobs[2].from + 70)")
    expect(live.get_by_text("BLOCKED", exact=True)).to_be_visible()
    expect(page.locator(".beat.now h3")).to_have_text("blocked")
    page.evaluate("seek(S.jobs[2].from)")
    page.wait_for_timeout(300)
    gap = page.evaluate("document.querySelectorAll('#rows .block')[2].getBoundingClientRect().left - $('rowhead').getBoundingClientRect().left")
    assert abs(gap) < 4, f"the playhead is {gap} px away from the beat it stands on"
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "a long timeline pushes the page sideways"
    page.evaluate("seek(S.jobs[2].from + 70)")
    page.wait_for_timeout(1500)
    page.screenshot(path=P / "out" / "player-board.png")

    changed = json.loads((P / "board.json").read_text(encoding="utf-8"))
    changed["beats"][2]["title"] = "FIXED LIVE"
    before = (P / "board.json").read_text(encoding="utf-8")
    (P / "board.json").write_text(json.dumps(changed), encoding="utf-8")
    page.evaluate("dispatchEvent(new Event('focus'))")
    expect(live.get_by_text("FIXED LIVE", exact=True)).to_be_visible()
    (P / "board.json").write_text(before, encoding="utf-8")

    size = page.locator("#look [name=size]")
    size.fill("88")
    page.wait_for_function("S.look.size === 88")
    assert read("board.json")["look"] == {"size": 88}
    expect(page.locator(".beat").get_by_text("Changed since the last render")).to_have_count(4)
    page.screenshot(path=P / "out" / "player-look.png")
    page.get_by_role("button", name="Reset look").click()
    page.wait_for_function("S.look.size === 66")
    expect(page.get_by_text("Changed since the last render")).to_have_count(0)

    page.evaluate("seek(S.jobs[1].from - 20)")
    start = page.evaluate("frame()")
    page.get_by_role("button", name="Play").click()
    page.wait_for_timeout(3000)
    played = page.evaluate("frame()") - start
    assert played > 40, f"live preview played only {played} frames in 3 s"
    page.get_by_role("button", name="Pause").click()
    page.screenshot(path=P / "out" / "player-live.png")
    page.get_by_role("tab", name="Final").click()
    page.wait_for_function("video.readyState >= 1")
    page.get_by_role("button", name="Jump here").nth(2).click()
    page.locator("#text").fill("Make this title bigger <b>now</b>")
    page.get_by_role("button", name="Add note").click()
    expect(page.locator(".note")).to_contain_text("<b>now</b>")
    assert read("notes.json")[0]["beat"] == "blocked"
    page.set_viewport_size({"width": 420, "height": 860})
    page.screenshot(path=P / "out" / "player-narrow.png", full_page=True)
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "page scrolls sideways when narrow"
    assert not errors, errors
print("player check passed")
