# video-autopilot-kit (Hao0321) — research notes

Clone: `research/repos/src/video-autopilot-kit` (depth 1, v0.25.0). Docs are mostly Traditional Chinese, translated here. Code was not run.

## Coverage, stated honestly
The repo has 352 tracked files and about 3.4 MB of text. Most of the size is pipeline plumbing: release, sync, privacy-sanitiser, receipt and contract code under `src/`, `scripts/` and `codex-skill/`, plus a 113 KB `CHANGELOG.md`. I listed every file. I read these in full: `README.en.md` (head), `knowledge/shorts-mastery-2026.md`, `knowledge/script-retention-craft.md`, `knowledge/shorts-reels-best-practices.md`, `knowledge/viral-short-playbook.md`, `knowledge/teaching-niche-playbook.md`, `knowledge/vertical-teardown-method.md`, most of `knowledge/ig-caption-patterns.md`, `references/caption-art-direction.md`, `references/shorts_reels_2026_best_practices.md`, `references/native-reel-scenes.md` and `references/script-retention-2026.md`. For the rest I read the constant blocks of `src/longform_maker/shorts_gate.py`, `pace_gate.py` and `script_gate.py`, and grepped every numeric rule line out of `references/editing-craft-pacing-delivery.md`, `editing-craft-picture-audio.md` and `editing-wave6-2026.md`. I did not read every line of the 352 files, or the long niche and YouTube-algorithm docs (`niche-editing-grammar.md`, `youtube-algorithm-*.md`, `genre-editing-craft.md`, the MrBeast maps, the Beyblade and drama pipelines). In the paths below, `references/` means `codex-skill/video-autopilot/references/`.

**Coverage, second pass.** I added these:
- Read in full: the software/AI-demo and teaching sections of `references/niche-editing-grammar.md`, the knowledge/teaching-shorts section of `knowledge/genre-editing-craft.md`, `references/genre-copy-grammar-2026.md`, `editing-wave5-finecut-2026.md`, `editing-master-techniques.md`, `editing-techniques-2026.md`, `camera-transition-and-value-visualization.md`, and §1-9 of `knowledge/premium-motion-fx.md`.
- Read by headings and numeric lines: `knowledge/video-craft-playbook.md`, `script-style-framework.md`, `viral-playbook-framework.md`, `references/mrbeast-and-yingshi-benchmark.md`, and the other genres in `genre-editing-craft.md` (gaming, unboxing, pets).
- Code constants read: `music_engine.py`, `word_captions.py`, `script_rhythm.py`, `rhythm_templates.py` and `mrbeast_editing_system.py`.
- Release, privacy, sync and receipt code (`scripts/public_*`, `src/release_*`, `workflow_*`): skimmed. It only matches craft words because it sanitises the docs (synthetic fixtures). It holds no creative rules.
- Still not read line by line: the Beyblade, drama and interview pipelines, the YouTube-algorithm and compliance docs, `music-video-motion.md`, `three-d-and-subject-fx.md`, color science, the publish hub, and the CHANGELOG. These are off-topic for reels craft.

## 1. What it does, and its moat
It is a planning and QA layer ("VA") for AI-agent video editing. Claude Code or Codex writes an `edit-plan/v4`. The author's separate Windows app, Editkin, audits it, applies it atomically and renders it. VA then runs delivery QA, builds a publish package and logs outcomes. As of v0.25 it renders nothing itself; the old FFmpeg renderers are retired (`README.en.md`).

The moat is not the code. It is two things:
- **Taste turned into gates.** Craft rules become asserts with labels (S-A to S-S in `shorts_gate.py`, script checks in `script_gate.py`, shot-length profiles in `pace_gate.py`). The thesis is "Shorts aren't cut from memory, they're blocked by gates" (`knowledge/shorts-mastery-2026.md`).
- **Evidence discipline.** It grades every rule PROVEN, PLAUSIBLE or SPECULATIVE. Rules backed only by samples of successful videos only warn and never block. It repeatedly says "calibrate with your own channel data", and makes words-on-screen claims prove their source.

Other kits ship prompts. This one ships a measured teardown method and the self-critique ("a gate that blocks good videos is worse than no gate").

## 2. Concrete rules

### Hooks and opening
- First cut at or before 2.0 s (S-C, `FIRST_CUT_MAX = 2.05`). The 2 s mark is when the hook must land; the 3 s mark is when the platform reads retention. Land the hook by 2 s so the 3 s number looks good. (`knowledge/shorts-reels-best-practices.md`, `shorts_gate.py`)
- First 2 s: the subject's name in big type plus one line saying what it is. Before cutting, write one sentence on what the viewer should remember (S-A). (`knowledge/shorts-mastery-2026.md`)
- The first frame is the thumbnail equivalent. Use a high-contrast close-up (a face or object) or leading lines, never an atmospheric wide shot. Export the first frame as a still and ask whether you would stop for that single image (S-M, S-N). Warn if the first frame is less than 60% as sharp as the sharpest frame in the pool (S-Q). (same file, `shorts_gate.py`)
- Put the strongest frame first. Shorts have no room to save the best for last. (S-M)
- Hook length is 10-14 characters (Chinese). The three formulas that work across niches are contrarian claim, mistake warning and list preview. Teaching content can run 5-10 s longer than entertainment, which needs 1-2 s fast cuts. (`knowledge/shorts-reels-best-practices.md`)
- Cold open: no greetings or self-intro in the first two paragraphs ("hello everyone", "welcome back", "I'm X"). The first paragraph needs a result word or a number (`script_gate.py` `_BANNED_OPENERS`, `_RESULT_WORD_RE`). Open a curiosity loop. (`knowledge/script-retention-craft.md` §2)
- Hook triad within 15 s: confirm the promise, open a loop, give one line of credibility. Write the hook last, after the body, so it does not overpromise. One beat per sentence of 15 characters or fewer. (`knowledge/script-retention-craft.md`)
- Teaching first 15 s: 0-3 s transformation preview (broken, then 1 s cut to fixed; or the finished AI output, then a "3 steps" title). 3-8 s: name the concrete pain. 8-15 s: promise plus a demo preview, never an abstract "you'll learn X". "Today we'll teach you..." gets killed. (`knowledge/teaching-niche-playbook.md`)
- A counter-example worth knowing: one big teaching-channel short held a single talking-head shot for 14 s before the first cut, then ran 6 cuts in 8 s. The contrast is what wakes the viewer. (`knowledge/viral-short-playbook.md` A1)
- Reuse the same hook in three places: the first spoken line, the first on-screen caption and the first line of the post. (`knowledge/vertical-teardown-method.md` §6, §9 #15)

### Script structure and retention
- Three pillars fail independently: voice (sounds like you), audience language (a layperson understands it in 0.5 s) and rhythm. Fixing one does not fix the others. (`knowledge/script-retention-craft.md`)
- Jargon rule: every term is either something a layperson gets in 0.5 s or something your own past scripts already used. Each 0.5 s of decoding is a dip in retention; three jargon terms in a row is an exit point. Four word tiers: SPOKEN_OK, SUBSTITUTE, NEED_PAIR, HARD_BAN. Build them from your own transcripts by counting how many scripts a token appears in. (same)
- Six patterns for digesting a term: term then "in plain words..."; phenomenon first, name last; feature name plus what it lets you do; obscure word reduced to a visible effect; acronym plus "kind of like..."; black-box mechanism split into time plus conditions. (same §1)
- Main loop: plant an explicit open question and pay it off in the last third. Every loop you open must close. Always keep at least one loop open. (same §2)
- Rank the points: second-strongest first, strongest last, rising in between. (same)
- Ending in three steps: tie back to the promise, open a new gap toward the next video, and push one action only ("two CTAs = zero CTAs"). (same)
- Cut the first draft by 20-25%, but keep your signature phrases. (same)
- Breath test: sentences of 35-40 characters or fewer, read aloud. (same)
- Rhythm means variation in information density, not speaking fast. (same)
- Beats run 45 s or less; a question, number or twist at least every 90 s; re-hooks at 25%, 50% and 75%; no summary words ("in short", "that's all") before the end; flag paragraph openers like "and then" more than twice a minute. (`script_gate.py`, `knowledge/script-retention-craft.md` table)
- Never present an estimate as a real result, for example "you can earn X" computed from someone else's numbers. Ask: is this a real result or a projection? (`knowledge/vertical-teardown-method.md` §10)

### Length (platform-aware)
- YouTube Shorts: 13-25 s (gag or single surprise) or 45-60 s (tutorial or demo); 26-44 s is a dead zone. On IG and FB Reels the dead zone does not hold: two IG reels at 30-32 s performed normally. The gate allows 13-60 s for `ig_reels`. (`shorts_gate.py` `PLATFORM_RULES`, `knowledge/vertical-teardown-method.md` §8)
- Only run as long as the video can hold. Watch time per impression is the 2026 signal. (`knowledge/shorts-mastery-2026.md` S3)
- Swipe-away bands: under 15% top, 15-25% healthy, 25-35% hook problem, over 35% hook failure. Above 25%, fix the opening, never the middle. Healthy curve: over 80% at 3 s, over 60% at the midpoint, flat for the first 5 s. These come from second-hand sources with no links. (S6, S7)

### Pacing and cut lengths
- **The key finding: on vertical video, caption changes carry the pace, not cuts.** In 7 of 7 measured reels, captions changed faster than cuts did (1.1x to 8x). One 32 s reel had 5 cuts and 40 caption changes. AI-tool screen-recording reels had the lowest cut rate (20-25 cuts/min) and the highest caption rate (52-75 lines/min, 0.63-0.77 s median caption dwell). So for screen recordings, push the pace with captions and cards, not cuts: one card per action, changing every 0.6-0.8 s. (`knowledge/vertical-teardown-method.md` §3, §9 #4)
- Gate S-O warns if median caption dwell exceeds 1.8 s or there are fewer than 30 lines/min. It is warn-only because there is no failure control group. (`shorts_gate.py`)
- Pick one of three rhythm archetypes before cutting: beat-locked (1.0-1.2 s, std dev ≤0.32), narrative arc with voiceover (open 1.5-2.3 s, a burst of five 1.0 s cuts, steady 2-3 s, the longest shot to close at about 4.6 s), or static plus text-driven. (§4)
- Shorts shot-length profile: warn at 4.0 s, fail at 6.5 s, at least 18 cuts/min, flag 2 over-long shots in a row, at most 50% of transitions as effects. Also flag metronome-equal shot lengths (coefficient of variation under 0.11). (`pace_gate.py` PROFILES)
- Shorts average 2-4 s per cut. B-roll timings: cutaway or reaction 1-2 s, context 2-5 s, action chain 2-4 s per shot. Add a change if nothing moves for more than 8 s. Changing the image every 2 s feels anxious. (`references/editing-craft-pacing-delivery.md`)
- Slow, fast, slow arc: slow hook, fast demo, slow CTA. Cut when the caption changes. (`knowledge/viral-short-playbook.md` A2, A3)
- Screen recording: run the cursor at half speed (fast cursors are the top reason viewers rewind). A visual change every 2-3 s. (`knowledge/teaching-niche-playbook.md`)
- Silence trimming threshold for tutorials is 0.3-0.5 s; trimming everything sounds robotic. Cut points sit at about the first third of an action. Shot lengths that shrink as tension builds: 1.5, 1.0, 0.7, 0.4 s, then release on a long shot. (`references/editing-craft-picture-audio.md`)
- Use one deliberate break in the rhythm per section: a beat of silence plus a freeze frame before the key number. (`references/editing-craft-pacing-delivery.md`)

### Captions and on-screen text
- 50-80% of viewers watch muted. Captioned Reels gain 15-25% reach in the first 48 h (OpusClip claims). Show 2-3 words per chunk with the active word highlighted; 78.6% of viral videos animate captions. Keep captions within 100-200 ms of the voice. Use a heavy black-weight sans with a black stroke or box, at least 60 px on 1080x1920. (`knowledge/shorts-reels-best-practices.md`)
- Safe zone: avoid the top 20% and bottom 25%; out-of-bounds text costs 22% of watch time (claim). Captions in the lower-middle around y≈1180; hooks in the upper-centre 60%. Generic safe box: 900x1400 centred. (same)
- Measured bottom-placed captions sat at 64-70% of frame height. The caption position never moves within a video. (`knowledge/vertical-teardown-method.md` §5)
- Choose the font by how busy the background is: busy means heavy sans with a thick outline; clean means serif with wide tracking. (§5)
- White first: at most 35% non-white tokens and at most 2 non-white colours (S-I). Colour the sensory or payoff word only, never a whole sentence. Drop the colour if the word is more than 60% of the line. Numbers in gold; AI and tech in sky blue. Keep one colour per meaning. (`shorts_gate.py`, `references/caption-art-direction.md` §5)
- Prices and key numbers go in their own big type, not inside the sentence (one sample used about a third of the frame width). (`knowledge/vertical-teardown-method.md` §5)
- Reading speed: Chinese under 5 characters/s is comfortable, over 7 fails (S-R). For English, recalibrate. (`shorts_gate.py`)
- Captions are bound to segment index, never timed by hand, so they cannot land on the wrong segment. Captions never cross a cut. Padding 0.15 s, gap 0.12 s (S-F, S-H). (`shorts_gate.py`, `knowledge/shorts-mastery-2026.md`)
- Captions must read the real text on screen (the UI string, the price), never adjectives. If you can't read it, don't write it (S-J). (`knowledge/shorts-mastery-2026.md`)
- Three text layers kept apart: spoken captions, emphasis overlays (hook, number, twist, payoff) and editorial graphics. Kinetic kinds: impact (≤12 characters, scale 70%→112%→100% pop), ribbon (≤14, slides in diagonally on a colour block, used for "step N"), float left/right (≤8, for retorts). Kinetic captions are at most 40% of all captions; a 15-25 s short gets only 1-2 strong effects, with a clean hold between them. (`references/caption-art-direction.md` §2-3, `shorts_gate.py` S-S)
- Text animation: in and out over 6-12 frames (0.2-0.4 s at 30 fps), then at least 0.5 s still and readable. Per-word stagger 2-4 frames. Lower thirds slide or fade over 0.3-0.5 s and hold 3-5 s; no spins or bounces. Title card background pushes in 100→103% over 3-4 s. (`references/editing-craft-pacing-delivery.md`)
- Keep an identity strip (handle or series) on screen from 0.2 s to the end, offset from the caption band (S-E). (`knowledge/shorts-mastery-2026.md`)
- Callouts: never cover the cursor, the UI element being discussed or the zoom target. Place them in dead space, one at a time, for at most 5 s, in one style per video. (`references/editing-wave6-2026.md` W6B-7)

### Zooms and transitions
- A zoom is navigation: it must finish settling before the voice says the target word. Zoom start = word onset − zoom duration (350-500 ms) − 0.2 s. Emphasis animations (underline, counter) start on the word onset instead. (`references/editing-wave6-2026.md` W6B-8)
- Fire the zoom 1 s before the action. Auto-zoom only when there are 2 or more clicks within 3 s. Zoom about 2x, 350-500 ms, once every 3-4 s at most. Do not follow the cursor (motion-sickness risk). (`knowledge/teaching-niche-playbook.md`, `editing-wave6-2026.md`)
- Transitions: cut or fade 0.5-1 s, dissolve or wipe 1-2 s, whip 6-10 frames at 24 fps. Keep transitions to single digits per video. J/L cuts offset the audio 0.5-1 s. (`references/editing-craft-pacing-delivery.md`)

### Music, SFX and loudness
- Deliver at −14 LUFS integrated, −1 dBTP true peak, LRA 11, normalised in two passes. Mix levels: dialogue −6 to −12 dB, SFX −12 to −18 dB, music −18 to −25 dB. Duck music under voice with a sidechain (ratio about 8:1, attack 20 ms, release 400 ms) so it sits at 15-25%. Fade BGM in and out over 0.5-2 s. (`references/editing-craft-picture-audio.md`)
- Whoosh about 400-500 ms, peak on the same frame as the motion. Tie each SFX to its trigger: whoosh to zoom, pop to annotation, ding to counter. Never scatter them at random. Within the SFX band: impact about −12 dB, whoosh −15 dB, UI click −18 dB (felt, not heard). (same; `editing-wave6-2026.md` W6A-6)
- Audio pattern interrupts (BGM stops dead, energy shift, SFX punch, silence drop) belong at decision points. Put the first at 25-35 s, where new viewers drift. (`editing-wave6-2026.md` W6A-7)
- Cut on the downbeat or drop, not on every beat. (`editing-craft-picture-audio.md`)
- Instrumental-only reels: BGM at 0.40-0.45, starting from the loudest window. (`knowledge/shorts-mastery-2026.md`)
- A teardown trap: loudness measured on downloaded reels is platform normalisation, not a creator choice. Ignore it. (`knowledge/vertical-teardown-method.md` §1, §2-5)

### Loop and ending
- A true loop: the last frame matches the first, with no caption over the join. The second watch should reveal something new, so put an easter egg in the last second. A seamless loop alone only inflates raw views (S-D, S9). (`knowledge/shorts-mastery-2026.md`)
- End by fading the sound over 1-2 s rather than a hard cut. (`knowledge/viral-short-playbook.md` F3)

### CTA and post copy
- One action only. Info and deals content gets a share CTA framed as doing someone a favour; opinion and unboxing gets a question CTA for comments. Put a save CTA mid-video, justified by "you won't find this later". In this category likes are the weakest signal: shares outnumbered likes in all 3 samples. (`knowledge/vertical-teardown-method.md` §7, §9)
- Post length follows the CTA: if the CTA is in the video, the post is 2-3 lines plus tags; if it is in the post, write long. Six to fifteen characters per line, one idea per line. (§6)
- For AI tools, ship within 24-48 h of a model release. Comparison titles ("A vs B vs C") get 2.3x baseline (claim). Avoid hype titles ("INSANE", "ultimate guide"). (`knowledge/teaching-niche-playbook.md`)

### Added in the second pass

**Teaching and AI-tool shorts, the most on-target section** (`knowledge/genre-editing-craft.md`, "knowledge/teaching shorts")
- Hook in 0-2 s. Frame 1 shows the finished result. Stack three layers at once: a visual change, big text and one spoken line. Patterns: "you've been doing it wrong", a TL;DR of the whole conclusion in line one, a number promise ("3 steps"). The first-frame text has a number and a result word, but no tool name; the tool name goes in the second line.
- Length sweet spot 15-30 s; teaching can run 5-10 s longer; 35-45 s is the ceiling for knowledge reels. Talking head: a cut every 3-5 s. A static screen gets a visual change within 10 s at most.
- Standard 40 s arc: 0-2 s the result plus a big result line. 2-5 s "N steps" plus a flash of the step overview. 5-32 s one block per step (step card #N, demo, one key line), with a re-hook between steps ("step 2 is the key"). 32-38 s show the result again and call back the opening. 38-40 s CTA.
- Captions: word or phrase chunks of 3-5 words, 600-900 ms each. Type height 64-88 px, in the lower-middle third. White, with 1 keyword per line in an accent colour. A translucent bar is steadier than an outline. Cards carry only keywords: numbers, proper nouns, step #, action verbs.
- Clips cut from long videos need a new hook; a straight cut is "an excerpt, not a clip".

**Software / AI demo grammar** (`references/niche-editing-grammar.md`, software/AI demo section)
- Zoom 1.5x (2x for 1440p sources; 3x looks soft). In over 200 ms (snappy) to 350-500 ms (eased). Hold after a click: 0.8-1.2 s for short text, 1.5-2 s for forms and errors; never under 0.6 s, which reads as a glitch.
- At most 1 zoom per 3-4 s. Zoom back out to 1x before moving to a new area. Never pan while zoomed or while content scrolls.
- Always ease-in-out, never linear.
- Click ripple on every click in a step-by-step tutorial. Enlarge the cursor and hide it when idle. Spotlight busy UIs: radius 80-300 px, dim 40-90%.
- Speed up loading by 4-20x or cut it; never leave a spinner at 1x.
- Silence padding for tutorials 0.3-0.5 s; high-energy edits 40 ms left / 80 ms right.
- Callouts and arrows fade in over 200-300 ms, with short labels. Show a keystroke overlay in a corner.
- Put the recording in a frame with brand-colour padding, rounded corners and a shadow, never full-bleed raw. Enlarge fonts by 2-4 pt before recording. Record UI at 30 fps; 60 fps exposes cursor jitter.
- Open with the result (5-10 s of the finished output), then the steps. Restrained editing: transitions only on a real topic change.
- Tutorial talking head: cut silences, but leave room to breathe; use long takes for deep explanations (`niche-editing-grammar.md`, teaching section).
- Every spoken sentence is matched to its visual action. B-roll and zoom changes land at the end of a sentence, not mid-sentence (same).

**Motion and finishing** (`knowledge/premium-motion-fx.md`)
- A card that sits fully still for more than 5 s is a retention cliff. Give every still card a slow sub-pixel push and a 0.35 s fade-in.
- Hero number counter: ease-out-expo over about 1.8 s with fixed digit slots. On landing, a 2-frame scale pop 1.00→1.06→1.00, then a 6-frame glow pulse.
- Glow: two additive bloom layers (blur radius 4 at 60%, blur radius 16 at 30%).
- Stagger entrances: about 2.4-3 frames apart. Each element animates at least 2 properties (opacity 0→1 by the halfway point, plus translateY +24 px→0; key items also scale 0.95→1). If there are more than 10 elements, compress the cascade into 0.8 s.
- SFX aligned to cuts, landings and entrances within ±50 ms, computed from script-generated cut times.
- Captions: at most 1 emphasised keyword per line (scale 112% plus accent colour). Body captions get no animation (clarity beats effects). Chapter cards blur in over 280 ms.
- Hook template: 0-5 s the real payoff plus one result line; 5-15 s promise card; 15-30 s step one.
- Visual-change gaps: 7 s or less in the first 30 s. Flag any overlap of frozen picture and silence (freeze 3 s or more, silence 2 s or more).

**Effects budget and layering** (`references/mrbeast-and-yingshi-benchmark.md` §4, `camera-transition-and-value-visualization.md`)
- Add an effect only on a tagged event: promise, proof, state change, reveal or payoff. No event, no effect.
- Never the same effect grammar twice in a row; a clean hold after every 3 effect nodes. One main focus at a time; the captions, the label and the HUD never repeat the same sentence.
- Shorts: one strong structural move about every 6 s, with a clean shot after each strong camera move. Code, tables and proof default to a clean cut.
- Particles and flashes are overlays, not transitions. They come in only after the value lands.
- A parallax or whip cut needs 6-14 frames and a real shot pair; otherwise use a clean cut.
- Mask sheen: 0.25-0.6 s, once per object, opacity 0.45-0.68.

**Copy grammar** (`references/genre-copy-grammar-2026.md`)
- Four rules for all captions and copy: concrete nouns; one "reason to watch to the end" (an unresolved thing); keep the payoff detail and swap adjectives for verbs; end with an action (share with a named person, or a next step), never a request for likes.
- Fifth rule, readability: decide how long the shot holds first, then how many words fit.
- AI-teaching hook: a verifiable track record plus a contrast, e.g. "ran this tool 30 days, yesterday it caught 3 of my errors". Every number must be real.

**Fine-cut order** (`references/editing-wave5-finecut-2026.md`)
- Five passes in order: truth (every claim, caption and graphic matched to evidence), story, continuity (including GUI state), rhythm (never cut on a fixed timer), then polish. Leave a comprehension hold after dense information.

**Code constants that are creative rules**
- Music moods: hook and reveal at full band, 0 dB. Explanation sections are low-passed at 2 kHz and dropped 4 dB, so the music steps back. Unknown sections default to explain. A riser needs at least 30 s since the last one, 1.2 s long. (`src/longform_maker/music_engine.py`)
- Script interrupts: first by 30 s, then every 75±15 s. Re-hooks at 25/50/75%. Beats of 45 s or less. (`src/longform_maker/script_rhythm.py`)
- Shorts rhythm-scene pattern in seconds: [2, 3, 3, 3, 3, 4, 3, 3], grouped in 12 scenes. A 30 s rhythm video defaults to 8-12 meaningful scenes. (`src/rhythm_templates.py`, `references/rhythm-scene-templates.md`)
- Caption emphasis is applied automatically to numbers and money tokens at 112% scale in the accent colour. Line breaks never leave a dangling particle or conjunction at a line end. The particle lists are Chinese-specific, but the idea carries over to English: don't end a line on "the", "and" or "to". (`src/longform_maker/word_captions.py`)

**Other genres, rules that transfer** (`knowledge/genre-editing-craft.md`)
- Zoom punch: scale up 5-10% on the beat and snap back, with an impact SFX, at most 3-4 times per video.
- Slow down for 0.5-1 s before a climax, snap back on the drop.
- 0.3 s of silence before an impact (silence-to-impact).
- BGM at 15% or less under speech.
- End-card CTA as one line of text, 1 s or less, over the impact frame, instead of a spoken CTA, so the ending loops cleanly.

## 3. Fit for santa.claude (face in frame, Claude tutorials, Remotion)

**Directly usable**
- Caption-driven pacing for terminal and screen segments: one card or caption per action, changing every 0.6-0.8 s, no hard cuts inside a demo. Gate it in Remotion by computing median caption dwell (≤1.8 s) and lines/min (≥30) from `timeline.json`.
- Zoom settles before the keyword: compute the zoom start from whisper word timestamps (onset − 0.35-0.5 s − 0.2 s). Remotion `spring` and `interpolate` make this exact.
- First cut ≤2 s; a result-first cold open with no "hey guys, I'm..."; the transformation preview (broken prompt, then a 1 s cut to the working result). This fits the reel 3 snake test (DEC-10).
- Hard limits on caption styling: white first, at most 2 accent colours. Clay `#D97757` plays the role of the "gold" accent for numbers and payoff words. Captions stay in one fixed band at 64-70% of height. Big numbers get their own layer.
- Kinetic text budget: impact, ribbon and float kinds with character caps, at most 40% of captions, 1-2 strong pops per reel, in and out over 6-12 frames, then 0.5 s still.
- Audio: −14 LUFS and −1 dBTP at master, sidechain-ducked music, SFX tied to their triggers. Compatible with DEC-5 (music added in Instagram): apply the levels to any SFX baked into the render.
- Script rules: jargon must be digested (Claude terms like "context window" or "MCP" need a plain-words partner in the same beat), one CTA, main loop paid off in the last third, cut the draft by 20-25%, breath test.
- Length: IG Reels has no 26-44 s dead zone; 13-60 s is fine. Reel 2 at 53.65 s is in the tutorial band.
- The teardown method (§2 of `vertical-teardown-method.md`): ffprobe scene cuts plus a caption-band crop to measure competitor reels. This is cheap and could calibrate the channel's own numbers against the Instagram samples already in memory.
- Reuse the hook across the first spoken line, the first caption and the first line of the post.
- The 40 s teaching arc (result, "N steps", step cards with re-hooks, result again, CTA). This maps almost one-to-one onto the reel 3 three-prompt structure.
- Remotion-native motion specs: staggered entrances (2.4-3 frames, 2 or more properties), the hero counter (expo, pop, glow), an effect only on a tagged event with a clean hold after every 3, and music low-passed under explanation sections.
- Terminal cards: frame and padding instead of full-bleed, hold 0.8-2 s after each action, at most 1 zoom per 3-4 s, eased, never linear.

**Does not fit, or needs adapting**
- Editkin, `edit-plan/v4` and the Codex skill are a Windows app pipeline; the channel uses Remotion. Take the rules, skip the tooling.
- Chinese-specific numbers (5-7 characters/s, 10-14 character hooks, 260 characters/min) need English equivalents. The project's own 206 wpm measurement is the baseline.
- YouTube-only material: auto-dub, chapters, search titles, the 28-day end-of-life, the dead zone and long-form RPM.
- Travel and food rules: the address or GPS strip, price-sign reading and menu-rating post archetypes. The "identity strip from 0.2 s" idea can become a small persistent handle or series tag.
- The 14 s single-shot opening and the slogan-card, silhouette and price-anchor templates come from a course-sales short. Use them selectively and keep the channel's own signature, per the playbook's own integrate/calibrate/replace matrix.
- Many numbers (the 22% safe-zone penalty, +15-25% reach, 2.3x for comparisons, 78.6%) are third-party marketing claims, and the repo itself labels them unlinked or plausible. Treat them as hypotheses, not facts.
- Cursor-follow and auto-zoom from click telemetry only matter if screen recording comes back. DEC-10 makes reel 3 without screen recording.
