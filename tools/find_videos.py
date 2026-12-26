import json
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

import yt_dlp

CUTOFF = "20201111"
MIN_VIEWS = 10_000_000
PER_QUERY = int(sys.argv[1])
QUERIES = sys.argv[2:]

flat = yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "extract_flat": True, "playlistend": PER_QUERY})
full = {"quiet": True, "no_warnings": True, "skip_download": True}

candidates = {}
for q in QUERIES:
    url = f"https://www.youtube.com/results?search_query={quote(q)}&sp=CAMSAhgD"
    for e in flat.extract_info(url, download=False).get("entries", []):
        if (e.get("view_count") or 0) >= MIN_VIEWS and 900 <= (e.get("duration") or 0) <= 1260 and e.get("id"):
            candidates[e["id"]] = q


def detail(vid):
    with yt_dlp.YoutubeDL(full) as ydl:
        try:
            i = ydl.extract_info(f"https://www.youtube.com/watch?v={vid}", download=False)
        except Exception:
            return None
    return {"id": vid, "title": i.get("title"), "channel": i.get("channel"), "views": i.get("view_count"),
            "uploaded": i.get("upload_date"), "duration": i.get("duration"), "query": candidates[vid]}


with ThreadPoolExecutor(8) as pool:
    rows = [r for r in pool.map(detail, candidates) if r and r["uploaded"] and r["uploaded"] <= CUTOFF]

rows.sort(key=lambda r: -r["views"])
print(json.dumps({"candidates": len(candidates), "kept": len(rows), "rows": rows}, ensure_ascii=False))
