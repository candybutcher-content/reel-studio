import base64, json, os, sys, time
from pathlib import Path
# Needs a checkout of github.com/CandyButcher27/ask-chatgpt that provides gpt_bridge.py.
sys.path.insert(0, os.environ["GPT_BRIDGE_DIR"])
from playwright.sync_api import sync_playwright
from gpt_bridge import PROVIDERS, type_multiline, ensure_chrome

CFG = dict(PROVIDERS["gpt"], stop='[data-testid="stop-button"], button[aria-label^="Stop"]')
IMGS = """() => [...document.querySelectorAll('img[alt^="Generated image"]')].filter(i => i.naturalWidth > 800).map(i => [i.closest('[data-chatgpt-search-message-ids]')?.getAttribute('data-chatgpt-search-message-ids') || i.src, i.src])"""
GRAB = """async src => { const b = await (await fetch(src)).blob(); return await new Promise(r => { const f = new FileReader(); f.onload = () => r(f.result); f.readAsDataURL(b); }); }"""


def run(jobs_path, out_dir, chat=None, only=None):
    jobs = json.loads(Path(jobs_path).read_text(encoding="utf-8"))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    ensure_chrome(CFG["new_chat"])
    with sync_playwright() as p:
        b = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        pg = [x for c in b.contexts for x in c.pages if "chatgpt.com" in x.url][0]
        pg.bring_to_front()
        if chat:
            pg.goto(chat, wait_until="domcontentloaded")
            pg.wait_for_timeout(6000)
        for job in jobs:
            dest = out / f"{job['id']}.png"
            if dest.exists() or (only and job["id"] not in only):
                continue
            while pg.locator(CFG["stop"]).count():
                pg.wait_for_timeout(3000)
            seen = {m for m, _ in pg.evaluate(IMGS)}
            pg.wait_for_selector(CFG["composer"], timeout=30000)
            pg.locator(CFG["composer"]).first.focus()
            pg.keyboard.press("Control+A")
            pg.keyboard.press("Delete")
            type_multiline(pg, job["prompt"])
            pg.keyboard.press("Enter")
            t0, quiet, last = time.time(), 0, None
            while time.time() - t0 < 480:
                pg.wait_for_timeout(3000)
                new = [src for m, src in pg.evaluate(IMGS) if m not in seen]
                quiet = quiet + 1 if new and new[-1] == last and not pg.locator(CFG["stop"]).count() else 0
                last = new[-1] if new else None
                if quiet >= 3:
                    break
            new = [src for m, src in pg.evaluate(IMGS) if m not in seen]
            if not new:
                print(f"FAIL {job['id']}", flush=True)
                continue
            data = pg.evaluate(GRAB, new[-1])
            dest.write_bytes(base64.b64decode(data.split(",", 1)[1]))
            print(f"ok {job['id']} {time.time() - t0:.0f}s {pg.url}", flush=True)


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != "-" else None, set(sys.argv[4].split(",")) if len(sys.argv) > 4 else None)
