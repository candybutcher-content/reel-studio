# reel-studio

One repo for the Instagram reels and the HOUR BY HOUR YouTube channel: the editor, the renderers, the rules and the research.

- `editor/`: Python. Rough cut, take choice, storyboard timing, player server, render cache, check after render, study of reference reels, song suggestions. Entry point `python -m editor`.
- `engine/`: Remotion. `src/editor` + `src/visuals` render reel beats, `src/reels` holds past reels, `src/youtube` renders episodes.
- `styles/`: saved looks for reels.
- `docs/`: `reel_rules.md` (rulebook and channel decisions), `reel_plan.md`, `series_bible.md` (YouTube).
- `research/`: hooks, studied reels, repo notes, topic ideas, YouTube niche data.
- `reels/`, `episodes/`: scripts and assets per video.
- `tools/morning.py`: daily page on the user's own reels (Instagram API). `connect` once, `daily` for a new page in `projects/insights/morning.html`, `hermes` schedules it on WhatsApp.
- `projects/`: footage and renders. Ignored by git; this repo is public. Real footage is processed only in the private repo `reel-footage`, through `python -m editor cloud` and `pull`.

Skills: `insta` turns a raw script into a beat plan; `reel-edit` turns footage into a finished reel.

A reel in `reels/` with `script.txt` and `board.json` can be previewed before filming with the `storyboard` workflow.

Tests, type checks and smoke renders run on GitHub Actions (`ci.yml`), not on the user's computer. Trigger the `episode` workflow by hand; check `gh run list` first, because runners are shared with other repos.
