---
name: reel-edit
description: Edit a recorded talking-head take into a finished vertical reel with this repo's editor - rough cut, review player, storyboard, per-beat render, notes and revisions. Use when the user says "/reel-edit", gives raw footage to edit, or asks to change a beat, trim, caption or graphic in a reel project.
---

# reel-edit

Input: a project name and raw footage (one take, or several clips that play in file-name order).
Output: `projects/<name>/out/final.mp4`, 1080x1920 at 30 fps.

Run every command from the repo root as `uv run python -m editor <command> <name>`. Everything in `projects/` is ignored by git. Never commit footage, and never change the files in `raw/`.

There are three checkpoints where you stop and wait for the user: the rough cut, the storyboard and the final. Do not skip one unless they say so.

## Where the work runs

`cut`, `stills` and `render` are heavy, so run them on GitHub Actions in the private repo `reel-footage`, not on the user's computer:

1. `cloud <name> cut`, `cloud <name> stills` or `cloud <name> render` uploads what is needed and starts the run.
2. `pull <name>` fetches the result once the run is done, or says that it is still going.

The cloud uses the pushed version of this repo, so commit and push new visuals or styles first. `board`, `play` and `notes` are light and run locally. Run the plain `cut`, `stills` or `render` locally only if the user asks. Never send footage to a public repo, and never weaken the check that refuses to.

## 0. Setup (once per machine)

`uv sync`, then `npm install` in `engine/`, then `uv run python tools/fetch_fonts.py`. `ffmpeg` and Node must be on PATH.

## Before filming

A reel folder with `script.txt` and `board.json` can be watched before it is filmed. `plan <name>` guesses the word timing at the user's usual pace and puts a grey stand-in where they will be; then `play <name>` shows it. For a rendered preview, run the `storyboard` workflow with the folder name. It holds no footage, so it runs in this public repo. `cut` later replaces the stand-in with the real take, and the same `board.json` still fits because beats follow the spoken words.

## 1. Project

`new <name>` makes `raw/`, `references/` and `broll/`. Copy the footage into `raw/`. If there is a script, save its spoken words as plain text in `script.txt`: captions then use the script's spelling with the footage's timing. If the user names a reel folder such as `reels/05-hinge/`, take the script and the beat plan from its `script.md`.

### Edit it like a reel they love

`study <name> <video file>` measures a reference reel and writes `references/<file name>/`: `shots.jpg` (one frame per shot), `opening.jpg` (the first 3 s), `study.json` (cut times, rhythm, loudness, music bed, words and pace) and `style.json` (a draft in the format of `styles/`). Look at both pictures before planning. Then take over the rhythm, the order of shot types and the colours in `board.json`, and copy the draft to `styles/<style name>.json` only after fixing its colours by eye. Fonts and caption style are not measured. Pop-in words can count as an extra cut. Never reuse the footage, text or graphics of that reel.

## 2. Rough cut (checkpoint)

`cut <name>` normalizes the footage, transcribes it, and writes `words.json` and `cut.json`. It drops dead air and filler. Of a line said several times it keeps the best take: complete, no stumble, no long pause, and the last one when they are about equal. The list names the take that was kept. With a `script.txt`, a line the script says twice is kept twice.

Read the printed list yourself before showing it:
- A line marked `retake` that is not a repeat: set `keep` to true.
- A false start or a repeat it missed: set `keep` to false with a `reason`.
- A line marked `sound, no words`: something was heard that could not be transcribed. Ask the user to listen to it.
- Names heard wrong ("cloud" for "Claude"): fix `w` in `words.json`. Leave the times alone.

Then start `play <name> --no-open` in the background and give the user the address. They drop, restore, split and trim there, and it saves to `cut.json`. `cut` refuses to overwrite that file; `--force` throws their trims away, so ask first.

## 3. Storyboard (checkpoint)

This can start while the user reviews the cut. `board <name>` writes a plain first `board.json` with one beat per sentence. Replace its beats with a real plan, following `reels/reel_rules.md` (sections 4 to 6 and 11), then run `board <name>` again and fix every `PROBLEM` line. `stills <name>` renders one still per beat for the player's Storyboard tab.

```json
{
  "style": "clay",
  "stopwatch": true,
  "checklist": ["See the screen", "Tap the buttons"],
  "beats": [
    {
      "id": "blocked",
      "anchor": "But the app blocks",
      "layout": "full",
      "title": "NO SCREENSHOTS",
      "visual": {"type": "media", "props": {"src": "broll/blocked.mp4", "mark": [20, 70, 60, 12]}, "cues": ["blocks"]},
      "sfx": [{"name": "shutter", "on": "blocks"}],
      "ticks": 1,
      "motion": "the toast gets circled",
      "missing": ""
    }
  ]
}
```

- `id`: stable. Never rename one that has been reviewed; notes point to it.
- `anchor`: the beat's opening words, exactly as spoken. The beat starts there and runs until the next one, so trims move it along.
- `layout`: `face`, `mix` (graphic above, face in a box) or `full` (graphic only). Rotate them, and change something at least every 3 s.
- `zoom`: face framing, 1.0 to 1.4. Once `stills` has found the face, shots are placed so the chin stays above the captions, and a shot is tightened if it has to be.
- `cues`: words spoken in this beat. Each one times the next element of the visual.
- `ticks`: how many checklist items are done once this beat ends.
- `field`: background colour set of a graphic beat, for styles that have them. `poster` has `paper`, `accent` and `ink`. Change it from one graphic to the next.
- `person`: for face beats. `behind` puts the graphic behind the user's head, `cutout` swaps the room for the `field` colour, `silhouette` also turns the user black. Use `slam` with one short line: a second line ends up hidden by the hair. Keep it to a few beats per reel, the hook first: each one needs cutouts, which are slow. The live preview has no cutouts and shows the graphic in front; check these beats in the cloud stills.
- `track`: a short label. Corner marks then follow the user's face.
- `captions`: false hides the captions of a beat. Use it with `poster` and `cheat`, which already show the words.
- `motion`: what will move, in plain words, for the reviewer.
- `missing`: footage the user still has to record. Always flag it instead of faking a real screen.

Visuals live in `engine/src/visuals/`, one file each:

| type | props |
|---|---|
| `slam` | `lines`, `accent` (index of the coloured line) |
| `list` | `items`, `ticks` |
| `number` | `value`, `before`, `after`, `label` |
| `prompt` | `text`, `reply`, `speed` |
| `media` | `src` (a path inside the project), `from` in seconds, `fit`, `width`, `height`, `mark` as [x, y, w, h] in percent |
| `versus` | `left` and `right` with `title`, `score` and `lines`, `winner` |
| `poster` | `prop`, `strong` (the phrase or phrases to set large), `shape`, `size`, `tilt`. The spoken words are the headline |
| `cheat` | `rows` with `prop`, `word`, `means`; one cue per row |
| `game` | `games`, one or two, with `label`, `plain`, `sparks`, `end` (`eat`, `cross`, `crash`); the cue is that moment |
| `follow` | `before`, `after` |

Props are `door`, `plug`, `recipe`, `pizza`, `pizzabox`, `robot`, `scroll`, `notes` and `snake`. To add one, sculpt it in `tools/props.py`, push, and take the picture from the `props` workflow.

The player's look controls save to `look` in `board.json`: `accent`, `size`, `words`, `y` and `snap`. They belong to this reel and never change the shared style.

If a beat needs something else, add a file there with a default export that takes `VisualProps` from `../editor/kit`. It is picked up by name. `engine/src/reels/` holds the hand-built graphics of reels 1, 2 and 5 to borrow from. Sounds are in `engine/public/sfx/`; section 6 of the rules gives each one its job.

The Storyboard tab of `play <name>` plays the edited reel live, with rows for beats, words, graphics and sound. Nothing is rendered for it: change `board.json` or a visual, and the page updates when the user returns to it. It uses the small preview file, so picture quality and final loudness are only right in the render.

Stop for approval of the storyboard before rendering.

## 4. Render (checkpoint)

`render <name>` renders each beat as its own clip, joins them, and checks the frame count and the audio and video lengths. Clips are cached by content: a change to one beat renders only that beat. Changing a style, or a file in `engine/src/editor/`, renders all of them.

Render in the cloud by default (see "Where the work runs").

After a render, `check` looks for wrong loudness, a sound effect over the voice, missing sound, black or frozen pictures and broken cutouts. `pull` prints what it found as `CHECK` lines. Look at each one and fix it, or tell the user why it is fine. It does not judge the edit.

Look at the result yourself before handing it over: extract a frame sheet with ffmpeg and check it against section 10 of the rules.

## 5. Revisions

The user leaves timestamped notes in the player. `notes <name>` prints the open ones with their beat. Change only what each note asks, run `render`, report which beats were rendered, and set `done` to true in `notes.json`.

## 6. After approval

Offer to save the look: copy `styles/clay.json` to `styles/<style name>.json` with this reel's colours, fonts, caption position and motion. Offer to keep any new visual that would suit other reels. Footage, notes and boards stay in the project.

## Song for posting

Always finish a reel by naming one song. The user adds it in Instagram at a low volume; it is never rendered into the video.

1. From the script, decide the mood and the energy. Write 8 to 12 real songs that fit, mostly instrumental, as `Artist - Title`. Search the web for what is in use on Reels now, and leave out seasonal songs unless the reel is seasonal.
2. Run `music <name> "Artist - Title" "Artist - Title" ...`. It listens to the 30 s Apple preview of each song and ranks them: songs with singing go last, then those that are loud where speech is (1 to 4 kHz) or jump between loud and quiet. It writes `out/music.json`. The ranking knows nothing about mood, so choose from the top half by fit.
3. Tell the user: one song, two spares, why it fits, and the volume to start near. The volume puts the music about 20 dB under the voice, but assumes that Instagram's slider is linear, which is not measured. The BPM can be half or double the real one. Say that you have not heard the song and that it may be missing from Instagram's library; then they take a spare.

A reel full of sound effects can go without music.
