# HOUR BY HOUR: series bible

Channel: **HOUR BY HOUR**. Tagline: "History's worst days. Lived by you, hour by hour."
Assets: `brand/logo.png` (800x800 profile picture), `brand/banner.png` (2560x1440, text inside the 1546x423 safe area).

## Format (every episode)
- The viewer is "you": second person, present tense, a named everyday job (ep 1: a baker).
- A hard countdown in the title and on screen: "You have N hours to ...". The HUD shows HOUR nn and the hours left on every story beat.
- Exactly 3 choices, as cards with a timer ("CHOICE n OF 3"). The verdict near the end says what happened on each path.
- A side character on a parallel track who mirrors your night (ep 1: Pliny the Elder). Set it up mid-video ("Remember Pliny") and pay it off at the climax.
- Open with the disaster in the first 2 seconds, never a greeting. First spoken line names the time and the event.
- Chapters: Roman numeral + "HOUR n · NAME" cards, about every 60-75 s.
- A re-hook line closes most chapters ("But that's not what killed most of Pompeii."). Something on screen changes every 2-5 s.
- End: "How long did you last?" verdict table, one closing line, then "Which hour would you have left? Tell me in the comments." and a teaser for the next episode. No other CTA.
- Length: whatever the story needs, around 8-10 minutes. Don't pad (user, 2026-11-11).

## Script rules
- Read `shared/lessons.md` first: measured results from all video work.
- From `reels/reel_rules.md` and the repo notes in `shared/repos/`: but/therefore links instead of "and then"; short lines between long ones; real numbers only, hedged with "about" or "historians think" where sources disagree; no "in this video"; no hype words (insane, unbelievable, game-changer).
- Every claim gets a source in `youtube/episodes/<nn>/upload.md`.
- Pace: Edge TTS `en-US-AndrewNeural` at rate -4% reads about 158 wpm, so 1,400 words is about 9 minutes.

## Look
- Painted storybook stills generated with ChatGPT (one chat per episode so characters stay consistent): rich detailed backgrounds, cartoon figures with plain white round heads and black dot eyes, period clothing. No text inside the images.
- Stills cut one after another. Nothing inside a still moves; only overlays animate on top: countdown HUD, chapter cards, name tags, location pins, counters, choice panels, verdict list.
- Fonts: Anton (big text), Inter 800 (labels). Colours: ink `#120e10`, cream `#f3e6c8`, gold `#ffc933`, red `#e8472b`.
- Thumbnail: a generated still with "you" scared on the left, the countdown huge in gold on the right, 1-2 words on a red bar.
- English only (2026-11-12).

## Packaging (title, thumbnail, upload text)
Adapted from `shared/repos/youtube-agent-skill.md`. The limits come from that repo and are not measured by us.
- Title and thumbnail are one unit: same promise, different words. If the title gives the time, the thumbnail shows the danger or the choice instead.
- Write ten titles and keep two. Under 60 characters, with the subject inside the first 40. A number, name or date beats an adjective.
- At most three words of text on the thumbnail. One bright colour on a muted background. Check it at phone size.
- Write the three searches the episode should win. Their words belong in the title or the first two lines of the description.
- Chapters: the first is 0:00, at least three, each at least 10 seconds.
- Before picking an episode, run `uv run --only-group youtube python tools/outliers.py 3 30 @channel1 @channel2`: videos with at least 3 times their channel's median, out of its last 30.
- Shorts from an episode: 20-55 seconds that open on a complete thought, contain a turn and end on a line. Write a new first line for each.

## Layout
- `youtube/episodes/<nn>-<slug>/`: `script.json` (beats), `frames/` (stills), `upload.md` (title, description, tags, pinned comment), and after a render `video.mp4` and `thumbnail.jpg` (not in git).
- `engine/src/youtube/`: the Remotion composition `Frames`. `tools/episode_tts.py`: the Edge TTS voice.

## Pipeline
1. Write `youtube/episodes/<nn>-<slug>/script.json`: beats of `{img, text, clock?, big?, count?, tag?, pin?, chapter?, choice?, verdict?, pad?}`.
2. Generate the stills (one per `img`, plus `thumb`) and save them as 1920x1080 JPGs in `frames/`.
3. Run the `episode` workflow on GitHub Actions with `episode` and `mode`. It voices the script and renders `video.mp4`, `thumbnail.jpg` and `chapters.txt`.
4. Download the artifact into the episode folder and paste the chapters into `upload.md`.

## Episode queue
1. Titanic, 2 hours 40 minutes (rendered 2026-11-12).
2. Chernobyl / Pripyat (teased at the end of ep 1).

Ideas, not decided:
- Scott's last march back from the South Pole, 1912. A map with a red line that grows day by day would suit it. Look seen in instagram.com/p/DhVffo3H2aa; check the facts from scratch.
