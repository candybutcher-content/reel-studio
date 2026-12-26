import json
import sys
from urllib.parse import quote

import yt_dlp

SP, MIN_DUR, MAX_DUR, PER_QUERY = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
QUERIES = sys.argv[5:]

rows = {}
with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "extract_flat": True, "playlistend": PER_QUERY}) as ydl:
    for q in QUERIES:
        info = ydl.extract_info(f"https://www.youtube.com/results?search_query={quote(q)}&sp={quote(SP)}", download=False)
        for e in info.get("entries", []):
            d = e.get("duration") or 0
            if e.get("id") and MIN_DUR <= d <= MAX_DUR:
                rows[e["id"]] = {"id": e["id"], "title": e.get("title"), "channel": e.get("channel"),
                                 "views": e.get("view_count") or 0, "duration": d, "query": q}

out = sorted(rows.values(), key=lambda r: -r["views"])
print(json.dumps(out, ensure_ascii=False))
