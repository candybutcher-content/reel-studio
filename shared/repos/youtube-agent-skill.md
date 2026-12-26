# youtube-agent-skill (Jakeschincariol): research notes

Read 2026-12-27 at commit `a2feb21`, MIT, about 11.8K stars. 11 Claude skills and 7 small Python tools. Read in full: every SKILL.md except the hidden top lines, `hooks.json`, `hookscore.py`, `title.py`, `retention.py` and `swipe.py`. Not read: `chapters.py`, `deadair.py`. Nothing was run or installed.

## Taken over
- **Outliers against a channel's own median** (`swipe.py`). Raw views rank channel size, a multiple of the median ranks the idea. Own version that also fetches the videos: `tools/outliers.py`.
- **Title and thumbnail as one unit** (`yt-package`), **chapter limits** (`yt-chapters`), **search check** (`yt-seo`) and **how to pick a Short** (`yt-shorts`): rules in `youtube/series_bible.md`.

## Later
- **Retention against the script** (`yt-retention`). It splits the loss into the first 30 seconds, single drops and a steady slide, and names what was said at each drop. Ours can map a drop to a beat, because `episode_tts.py` writes each beat's length. Build it when the first uploaded episode has a retention export. Its "under 25% lost in the first 30 seconds is healthy" has no source.

## Skipped
- **Hook score** (`hookscore.py`): it counts words such as "you", "why" and numbers. Its own docs say that it barely separates a creator's hits from their misses.
- **The 21 hook formulas**: `shared/hooks_library.md` already covers the families.
- **Dead-air cutter**: `editor/cut.py` does this on the footage itself.
- **Plan, audit, comments**: general advice, nothing to use before there are uploads.
