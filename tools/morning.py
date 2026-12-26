"""Daily page about the user's own reels. `connect` once, then `daily`; `hermes` schedules it on WhatsApp. Standard library only, because Hermes runs it with its own Python."""
import datetime as dt
import getpass
import html
import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "projects" / "insights"
LOCAL = Path(os.environ.get("LOCALAPPDATA") or Path.home() / ".config")
LOGIN = LOCAL / "reel-studio" / "instagram.json"
API = "https://graph.instagram.com/"
METRICS = ["views", "reach", "likes", "comments", "saved", "shares", "ig_reels_avg_watch_time", "reels_skip_rate"]
SETTLED = 2
JOB = "reel-morning"


def load(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, path)


class Refused(Exception):
    pass


def get(path, token, **params):
    url = API + path + "?" + urllib.parse.urlencode({**params, "access_token": token})
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        # Only the message: the URL holds the token.
        try:
            why = json.load(e)["error"]["message"]
        except (ValueError, KeyError, TypeError):
            why = f"HTTP {e.code}"
    raise Refused(why)


def fresh_token(today):
    login = load(LOGIN, None)
    if login and (today - dt.date.fromisoformat(login["saved"])).days >= 7:
        # A token lasts 60 days and can be renewed for another 60 while it is still valid.
        login["token"] = get("refresh_access_token", login["token"], grant_type="ig_refresh_token")["access_token"]
        login["saved"] = today.isoformat()
        save(LOGIN, login)
    return login and login["token"]


def numbers(media, token):
    def ask(names):
        data = get(f"{media}/insights", token, metric=",".join(names))["data"]
        return {d["name"]: d["values"][0]["value"] for d in data if d.get("values")}

    try:
        return ask(METRICS)
    except Refused:
        # One metric that a reel does not have makes the whole request fail.
        found = {}
        for name in METRICS:
            try:
                found.update(ask([name]))
            except Refused:
                pass
        return found


def seconds(url):
    if not url or not shutil.which("ffprobe"):
        return None
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", url], capture_output=True, text=True, timeout=60)
    return round(float(r.stdout), 1) if r.returncode == 0 and r.stdout.strip() else None


def pull(history, token, today):
    me = get("me", token, fields="username,followers_count")
    history.setdefault("followers", {})[today.isoformat()] = me.get("followers_count")
    reels = history.setdefault("reels", {})
    # ponytail: newest 50 posts only, follow paging.next when the channel has more
    for m in get("me/media", token, fields="id,caption,media_product_type,permalink,timestamp,media_url", limit=50)["data"]:
        if m.get("media_product_type") != "REELS":
            continue
        reel = reels.setdefault(m["id"], {"posted": m["timestamp"][:10], "days": {}})
        first = next((x.strip() for x in (m.get("caption") or "").splitlines() if x.strip()), "Reel without caption")
        reel.update(title=first if len(first) <= 60 else first[:59].rstrip() + "…", link=m.get("permalink", ""))
        if not reel.get("length"):
            reel["length"] = seconds(m.get("media_url"))
        found = numbers(m["id"], token)
        if found:
            reel["days"][today.isoformat()] = found


def age(reel, day):
    return (dt.date.fromisoformat(day) - dt.date.fromisoformat(reel["posted"])).days


def at_age(reel, days):
    """The numbers a reel had when it was `days` old, or the closest ones known."""
    known = sorted(reel["days"])
    return reel["days"][next((d for d in reversed(known) if age(reel, d) <= days), known[0])]


def rates(reel, n):
    reach, length = n.get("reach"), reel.get("length")
    return {
        "hook": 100 - n["reels_skip_rate"] if n.get("reels_skip_rate") is not None else None,
        "watch": n["ig_reels_avg_watch_time"] / 10 / length if length and n.get("ig_reels_avg_watch_time") else None,
        "keep": 100 * (n.get("saved", 0) + n.get("shares", 0)) / reach if reach else None,
    }


WHY = {
    "hook": ("the opening held people", "too many left in the first 3 seconds. Rework the opening line"),
    "watch": ("people watched a large part of it", "people stayed for the opening, then left. Make the middle shorter"),
    "keep": ("people saved and shared it", "few people saved or shared it. Give them something to keep"),
}


def judge(history, today):
    rows, day = [], today.isoformat()
    reels = [r for r in history["reels"].values() if r["days"]]
    settled = [r for r in reels if age(r, day) >= SETTLED]
    for r in reels:
        known = sorted(r["days"])
        now, old = r["days"][known[-1]], age(r, known[-1])
        row = {**r, "now": now, "age": old, "rates": rates(r, now), "verdict": "too early", "why": "", "ratio": 0}
        before = [d for d in known if d < known[-1]]
        row["gained"] = now.get("views", 0) - r["days"][before[-1]].get("views", 0) if before else None
        others = [o for o in settled if o is not r]
        if old >= SETTLED and len(others) >= 2:
            usual = median(at_age(o, old).get("views", 0) for o in others)
            row["ratio"] = now.get("views", 0) / max(1, usual)
            row["verdict"] = "popped" if row["ratio"] >= 1.5 else "flopped" if row["ratio"] <= 0.5 else "normal"
            shift = {}
            for k, v in row["rates"].items():
                theirs = [x for o in others if (x := rates(o, at_age(o, old))[k]) is not None]
                if v is not None and theirs:
                    shift[k] = v / max(0.01, median(theirs)) - 1
            good = row["verdict"] == "popped"
            if shift and row["verdict"] != "normal":
                k = max(shift, key=shift.get) if good else min(shift, key=shift.get)
                if abs(shift[k]) >= 0.15 and (shift[k] > 0) == good:
                    row["why"] = WHY[k][0 if good else 1]
        rows.append(row)
    return sorted(rows, key=lambda r: r["posted"], reverse=True), len(settled)


def ready():
    found = []
    for board in sorted((ROOT / "reels").glob("*/board.json")):
        raw = ROOT / "projects" / board.parent.name / "raw"
        if not (raw.exists() and any(raw.iterdir())):
            found.append(board.parent.name)
    return found


def summary(history, today, waiting):
    rows, settled = judge(history, today)
    popped = sorted((r for r in rows if r["verdict"] == "popped"), key=lambda r: -r["ratio"])
    flopped = sorted((r for r in rows if r["verdict"] == "flopped"), key=lambda r: r["ratio"])
    days = sorted(history.get("followers", {}))
    count = history["followers"][days[-1]] if days else None
    change = count - history["followers"][days[-2]] if len(days) > 1 and None not in (count, history["followers"][days[-2]]) else None
    nxt = []
    if popped:
        nxt.append(f"A follow-up to \"{popped[0]['title']}\". It did {popped[0]['ratio']:.1f} times your usual views.")
    nxt += [f"Reel {name}. Script and storyboard are ready." for name in waiting]
    if not nxt:
        nxt.append("Nothing is scripted. Pick an idea and write the next script.")
    note = "" if settled >= 5 else f"Only {settled} {'reel is' if settled == 1 else 'reels are'} older than {SETTLED} days. Treat this as a hint, not proof."
    if settled < 3:
        head = "Not enough reels to compare yet"
    elif not popped and not flopped:
        head = "No reel stands out today"
    else:
        head = ", ".join(p for p in (popped and f"{len(popped)} popped", flopped and f"{len(flopped)} flopped") if p)
    return {"rows": rows, "popped": popped, "flopped": flopped, "followers": count, "change": change, "next": nxt, "note": note, "head": head, "day": today}


def signed(n):
    return "" if n is None else f"{n:+,}"


def message(s):
    lines = [f"*Reels, {s['day']:%d %b}*"]
    if s["followers"] is not None:
        lines.append(f"Followers: {s['followers']:,}" + (f" ({signed(s['change'])})" if s["change"] is not None else ""))
    for name in ("popped", "flopped"):
        if s[name]:
            lines += ["", f"*{name.capitalize()}*"] + [f"- {r['title']}: {r['now'].get('views', 0):,} views" + (f". Likely because {r['why']}." if r["why"] else "") for r in s[name][:3]]
    if not s["popped"] and not s["flopped"]:
        lines += ["", s["head"] + "."]
    fresh = [r for r in s["rows"] if r["verdict"] == "too early"]
    if fresh:
        lines += ["", "*Too early to judge*"] + [f"- {r['title']}: {r['now'].get('views', 0):,} views" for r in fresh[:3]]
    lines += ["", "*Film next*"] + [f"{i}. {x}" for i, x in enumerate(s["next"][:3], 1)]
    return "\n".join(lines + (["", s["note"]] if s["note"] else []))


CSS = """
@font-face{font-family:Tanker;src:url(../../engine/public/fonts/Tanker-Regular.woff2)}
@font-face{font-family:Satoshi;src:url(../../engine/public/fonts/Satoshi-Bold.woff2);font-weight:700}
@font-face{font-family:Satoshi;src:url(../../engine/public/fonts/Satoshi-Black.woff2);font-weight:900}
*{box-sizing:border-box;margin:0}
body{background:#F3E8D2;color:#15110D;font:400 17px/1.5 'Segoe UI',system-ui,sans-serif;padding:clamp(20px,4vw,56px);max-width:1180px;margin:auto}
header,ol,a,dd,.said{font-family:Satoshi,'Segoe UI',sans-serif}
header{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 32px;font-weight:700}
h1{font:400 clamp(48px,9vw,112px)/1 Tanker,Impact,sans-serif;margin:36px 0 12px;text-wrap:balance}
h2{font:400 32px/1.1 Tanker,Impact,sans-serif;margin-bottom:14px}
.note{max-width:60ch}
.next{background:#E5381F;color:#15110D;margin:40px 0;padding:28px 32px 30px;border-radius:6px}
ol{padding-left:1.3em;font-size:20px;font-weight:700}li+li{margin-top:8px}
article{display:grid;grid-template-columns:minmax(0,1fr) repeat(5,108px);gap:4px 20px;align-items:start;padding:18px 0;border-top:2px solid #15110D}
a{color:inherit;font-weight:700;font-size:19px;text-underline-offset:4px;text-decoration-thickness:1px}
a:hover{color:#A32411}a:focus-visible{outline:3px solid #A32411;outline-offset:3px}
dl{display:contents}dl div{display:flex;flex-direction:column-reverse}
dt{font-size:14px}dd{font-size:24px;font-weight:900;line-height:1.2;font-variant-numeric:tabular-nums}
.popped{color:#A32411}.said{font-weight:700}
@media(max-width:860px){article{grid-template-columns:repeat(3,1fr)}article>section{grid-column:1/-1}}
"""


def page(s):
    e = html.escape
    pct = lambda v: "–" if v is None else f"{v:.0f}%" if v >= 10 else f"{v:.1f}%"
    cards = []
    for r in s["rows"]:
        old = "Posted today." if r["age"] <= 0 else f"{r['age']} day{'s' if r['age'] > 1 else ''} old"
        said = r["verdict"].capitalize() + (f": {r['why']}." if r["why"] else "")
        cells = [("views", f"{r['now'].get('views', 0):,}"), ("new views", signed(r["gained"]) or "–"), ("stayed past 3 s", pct(r["rates"]["hook"])),
                 ("watched", pct(r["rates"]["watch"])), ("saved, shared", pct(r["rates"]["keep"]))]
        title = f'<a href="{e(r["link"])}">{e(r["title"])}</a>' if r.get("link", "").startswith("https://") else e(r["title"])
        cards.append(f'<article><section>{title}<p><span class="said {r["verdict"].split()[0]}">{e(said)}</span> {old}</p></section><dl>'
                     + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in cells) + "</dl></article>")
    people = "" if s["followers"] is None else f"{s['followers']:,} followers" + (f", {signed(s['change'])} since the last check" if s["change"] is not None else "")
    return (f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Reels, {s["day"]:%d %B}</title><style>{CSS}</style>'
            f'<header><span>{s["day"]:%A, %d %B}</span><span>{people}</span></header><main><h1>{e(s["head"])}</h1><p class="note">{e(s["note"])}</p>'
            f'<section class="next"><h2>Film next</h2><ol>{"".join(f"<li>{e(x)}</li>" for x in s["next"][:4])}</ol></section><h2>Every reel</h2>{"".join(cards) or "<p>No reels found on this account.</p>"}</main></html>')


def connect():
    token = getpass.getpass("Paste the Instagram token (it stays hidden): ").strip()
    me = get("me", token, fields="username,account_type")
    save(LOGIN, {"token": token, "saved": dt.date.today().isoformat()})
    print(f"connected to {me['username']} ({me.get('account_type')}). The token is in {LOGIN}, outside the repo.")


def daily():
    today = dt.date.today()
    token = fresh_token(today)
    if not token:
        # Nothing on stdout, so Hermes stays quiet until the account is connected.
        return print("not connected yet: run `python tools/morning.py connect`", file=sys.stderr)
    history = load(OUT / "history.json", {})
    pull(history, token, today)
    save(OUT / "history.json", history)
    s = summary(history, today, ready())
    (OUT / "morning.html").write_text(page(s), encoding="utf-8")
    print(message(s))


def hermes():
    scripts = LOCAL / "hermes" / "scripts"
    scripts.mkdir(exist_ok=True)
    (scripts / f"{JOB}.py").write_text(f"import runpy, sys\nsys.argv = ['morning.py', 'daily']\nrunpy.run_path({str(Path(__file__).resolve())!r}, run_name='__main__')\n", encoding="utf-8")
    if JOB in subprocess.run(["hermes", "cron", "list"], capture_output=True, text=True, encoding="utf-8").stdout:
        return print(f"{JOB} is already scheduled")
    subprocess.run(["hermes", "cron", "create", "0 9 * * *", "--name", JOB, "--no-agent", "--script", f"{JOB}.py", "--deliver", "whatsapp", "--catch-up", "on"], check=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    steps = {"connect": connect, "daily": daily, "hermes": hermes}
    if len(sys.argv) != 2 or sys.argv[1] not in steps:
        raise SystemExit("usage: python tools/morning.py connect | daily | hermes")
    try:
        steps[sys.argv[1]]()
    except Refused as e:
        raise SystemExit(f"Instagram refused: {e}")
    except urllib.error.URLError as e:
        raise SystemExit(f"could not reach Instagram: {e.reason}")
