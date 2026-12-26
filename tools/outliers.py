import json
import statistics
import sys

MIN_VIDEOS = 8


def rank(videos, least):
    if len(videos) < MIN_VIDEOS:
        return None, []
    median = statistics.median(v["views"] for v in videos)
    if not median:
        return 0, []
    hits = [v | {"multiple": round(v["views"] / median, 1)} for v in videos if v["views"] >= least * median]
    return median, sorted(hits, key=lambda v: -v["multiple"])


def recent(channel, count):
    import yt_dlp

    opts = {"quiet": True, "no_warnings": True, "extract_flat": True, "playlistend": count}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(f"https://www.youtube.com/{channel}/videos", download=False)
    return [{"channel": channel, "id": e["id"], "title": e.get("title"), "views": e["view_count"], "duration": e.get("duration")}
            for e in info["entries"] if e.get("view_count") is not None]


def main(least, count, *channels):
    rows = []
    for c in channels:
        videos = recent(c, int(count))
        median, hits = rank(videos, float(least))
        print(f"{c}: {len(videos)} videos, " + ("too few for a median" if median is None else f"median {median:,.0f}"), file=sys.stderr)
        rows += hits
    print(json.dumps(sorted(rows, key=lambda v: -v["multiple"]), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
