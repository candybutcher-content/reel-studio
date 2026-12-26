# reel-studio

One repo for all video work. Each part keeps its own scripts, rules and research; the tools and lessons are common.

Parts:
- `reels/`: the user's own filmed reels. `reel_rules.md` (rulebook and channel decisions), `reel_plan.md`, `ideas.md`, `scorecard.md`, `research/` (studied reels), and one folder per reel.
- `auto-reels/`: AI-generated reels. `workflows.md` lists the workflows to try. Nothing is built yet.
- `youtube/`: the HOUR BY HOUR channel. `series_bible.md` (rules and episode queue), `episodes/`, `research/` (niches, reference channels, candidate videos).

Common:
- `shared/`: `lessons.md` (what worked, across all parts; read it before writing any script), `hooks_library.md`, `topics/`, `repos/` (notes on other people's tools).
- `editor/`: Python. Rough cut, take choice, storyboard timing, player server, render cache, check after render, study of reference reels, song suggestions. Entry point `python -m editor`.
- `engine/`: Remotion. `src/editor` + `src/visuals` render reel beats, `src/reels` holds past reels, `src/youtube` renders episodes.
- `styles/`: saved looks for reels.
- `docs/architecture.md`: how the reel editor works.
- `tools/morning.py`: daily page on the user's own reels (Instagram API). `connect` once, `daily` for a new page in `projects/insights/morning.html`, `hermes` schedules it on WhatsApp.
- `projects/`: footage and renders. Ignored by git; this repo is public. Real footage is processed only in the private repo `reel-footage`, which runs `editor/` and `engine/` from this repo's root, through `python -m editor cloud` and `pull`.

Skills: `insta` turns a raw script into a beat plan; `reel-edit` turns footage into a finished reel.

A reel in `reels/` with `script.txt` and `board.json` can be previewed before filming with the `storyboard` workflow.

Tests, type checks and smoke renders run on GitHub Actions (`ci.yml`), not on the user's computer. Trigger the `episode` workflow by hand; check `gh run list` first, because runners are shared with other repos.
