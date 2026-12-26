# Anil-matcha/AI-Youtube-Shorts-Generator

Clone: `research/repos/src/anil-shorts`, commit `48170d4` (2026-11-03), shallow. MIT. All line refs below are against that commit. Repo code was read, not run.

## Coverage

Every text file opened in full (cat -n), 22 files total:

| File | Lines | What it is |
|---|---|---|
| `README.md` | 313 | Marketing + usage |
| `.claude/skills/youtube-shorts-generator/SKILL.md` | 156 | Claude Code skill wrapping the pipeline |
| `main.py` | 73 | CLI |
| `shorts_generator/__init__.py` | 3 | export |
| `shorts_generator/pipeline.py` | 123 | api/local dispatcher |
| `shorts_generator/highlights.py` | 306 | **all LLM prompts, scoring, dedupe** |
| `shorts_generator/clipper.py` | 41 | API-mode crop (delegates to MuAPI `/autocrop`) |
| `shorts_generator/downloader.py` | 36 | MuAPI download |
| `shorts_generator/transcriber.py` | 76 | MuAPI Whisper |
| `shorts_generator/muapi.py` | 97 | submit/poll client |
| `shorts_generator/config.py` | 67 | env settings, VAD defaults |
| `shorts_generator/local/__init__.py` | 6 | docstring |
| `shorts_generator/local/clipper.py` | 167 | **ffmpeg cut + OpenCV face-tracking crop** |
| `shorts_generator/local/downloader.py` | 135 | yt-dlp |
| `shorts_generator/local/transcriber.py` | 162 | faster-whisper + .srt cache |
| `shorts_generator/local/llm.py` | 62 | OpenAI / Gemini call |
| `.env.example`, `.gitignore`, `requirements.txt`, `requirements-local.txt`, `LICENSE` | 12/8/2/10/21 | config |

`assets/video-demo-thumb.png` is binary (not read).

## 1. What it does, and the moat

Takes a long YouTube video, transcribes it with Whisper, has an LLM pick and score (0-100) "viral" segments from the timestamped transcript, drops overlapping picks, and crops the top N to 9:16. Two backends: the paid MuAPI (download, Whisper, gpt-5-mini, autocrop all remote) or local (yt-dlp, faster-whisper, OpenAI/Gemini, ffmpeg + OpenCV).

Why it exists: it is a lead magnet for MuAPI. The README pitches it as a free alternative to Opus Clip, Klap, SubMagic and similar tools (README.md:6), the default mode needs a MuAPI key (main.py:27, config.py:7), and the README twice sends people to the paid "AI Clipping API" for "better results" (README.md:13-15, 57, 294). The highlight logic says it is ported from ViralVadoo, the author's own SaaS (highlights.py:3).

Moat: thin. Unlike Opus Clip, it gives you a **readable, editable virality rubric** (an 8-signal ranked list plus the system prompt) and JSON output with a hook line and a one-line reason for each clip. Everything else is commodity: the face tracking is a Haar cascade, it burns in **no captions**, and it has no B-roll, zooms or music. The 5.7k stars come from the "free Opus Clip" pitch, not from technical depth.

## 2. Every concrete rule

### 2a. What makes a clip score high (virality rubric)

The criteria are ranked by impact, highest first (highlights.py:29-39). Paraphrased:

1. **Hook moments**: a line that creates instant curiosity. Example openers given: "The secret is...", "Nobody talks about...", "I was completely wrong about..." (line 31).
2. **Emotional peaks**: real surprise, laughter, anger, vulnerability or excitement; raw, unscripted reactions (line 32).
3. **Opinion bombs**: polarising or counter-intuitive claims that make viewers pick a side (line 33).
4. **Revelations**: a surprising fact, stat or confession that changes how the viewer sees the topic (line 34).
5. **Conflict/tension**: disagreement, pushback, or a problem tackled head-on (line 35).
6. **Quotable one-liners**: a sentence that stands alone as a quote card (line 36).
7. **Story peaks**: the climax, twist or payoff of an anecdote (line 37).
8. **Practical value**: a concrete tip or hack the viewer can use immediately (line 38).

System prompt rules (highlights.py:42-61):
- Persona: an "elite short-form video editor" who has studied thousands of viral clips (line 42).
- Every clip must **open with a hook that grabs attention within the first 3 seconds** (line 51).
- **Never cut mid-sentence or mid-thought**; each clip must stand on its own (line 53).
- Clips must not overlap much (line 54).
- Score 0-100 for **viral potential, not general quality** (line 55).
- For each clip, return the single best `hook_sentence` (the line that would stop a scroller) and a one-sentence `virality_reason` (lines 57-58).
- Output fields: title, start_time, end_time, score, hook_sentence, virality_reason (line 61).

Supporting logic:
- A first LLM pass classifies the content type (podcast, interview, tutorial, lecture, commentary, debate, vlog or other) and density (low, medium or high) from the first 25 segments, capped at 3000 characters. Both values are fed into the prompt (highlights.py:23-26, 163-171, 215-216). Nothing branches on them; the model is just told.
- It asks for about 2x the requested clip count so dedupe has room: `max(num_clips*2, 5)`, capped at duration/90 and at 8 (highlights.py:208-212). The implied density is about **one clip candidate per 90 s of source**.
- Dedupe: sort by score, and drop a clip if it overlaps more than 50% of its own length with a higher-scored clip already kept (highlights.py:251-269).
- Videos of 30 min or longer are split into 20 min chunks with 60 s overlap (highlights.py:64-66, 179-197, 287).
- SKILL.md's example output shows what a good title, hook and reason look like: a number plus regret in the hook, then a peak on a contrarian lesson (SKILL.md:112-117).
- The SKILL.md paraphrase of the rubric adds two wordings worth keeping: revelations as "wait, what?" reframes, and quotables as "screenshot-worthy" (SKILL.md:52-54).

### 2b. Clip length

- Prompt (the value actually used): **sweet spot 45-90 s**. Go down to 20-44 s only for a perfect standalone one-liner, and up to 91-180 s only when a story needs the full arc to land (highlights.py:52).
- SKILL.md says "aim for 30-75s" (SKILL.md:57). This **contradicts** the prompt. The code uses 45-90.
- The code enforces no length limit. It only clamps start and end to the video duration and rejects clips where end is not after start (highlights.py:138-147).

### 2c. Captions / subtitles

**None.** No file draws text, burns in subtitles, or sets a font, size, position, colour or words per line. The only subtitle-like output is the local transcript cache, a plain `.srt` with one Whisper segment per cue that is never burned in (local/transcriber.py:40-53). Any caption styling in API mode would happen inside MuAPI's `/autocrop`, which is opaque (clipper.py:14-21).

### 2d. Crop / framing (local mode, local/clipper.py)

- Takes the largest crop at the target aspect ratio that fits the frame; for 16:9 to 9:16 that is the full height with a narrow width. Width and height are rounded down to even numbers (lines 59-67).
- Detects faces with a **Haar frontal-face cascade** on every frame: scaleFactor 1.1, minNeighbors 5, minSize 40x40 (lines 69, 83).
- When several faces are found it keeps **the largest**, on the assumption that it is the speaker (line 86).
- Smoothing: an exponential move toward the new face centre at **0.15 per frame** (lines 76, 93-96). At 30 fps the crop gets about 99% of the way to a new position in roughly a second. There is no hold or dead-zone and no scene-cut detection.
- With no face found it holds the last centre, or uses the frame centre if no face has been seen yet (lines 97-98).
- Moves both x and y, clamped to the frame (lines 101-102). For 16:9 to 9:16 the y offset is always 0 because the crop is full height.
- Cuts are re-encoded with libx264 at preset fast, CRF 20, and AAC audio at 128k (lines 27-35). The crop pass writes `mp4v` and then remuxes the audio (lines 72, 110-120).
- SKILL.md claims API mode handles face tracking and screen recordings with "no Haar cascades" (SKILL.md:60). That cannot be checked: it is MuAPI's black box.

### 2e. Pacing / editing

None. The repo has no jump cuts, silence removal, zooms, B-roll, music or transitions. Each clip is a straight contiguous cut from start to end time. The only pacing rule is the 3 s hook (highlights.py:51) plus the rule against cutting mid-thought (line 53).

### 2f. Transcription details worth knowing

- faster-whisper uses beam size 5 and turns off `condition_on_previous_text`, which helps avoid repetition loops (local/transcriber.py:135-140).
- VAD is off by default; the code comment says VAD is too aggressive on content that mixes speech and music (config.py:23-28).

## 3. Fit for santa.claude (face-in-frame Claude tutorial reels)

### Directly usable

**Hooks**
- Use the **3-second hook rule** as a hard gate for every reel script: the first spoken line must be a curiosity line, not a greeting. DEC-1's opener ("a lot of people around me use Claude") is a soft social-proof opener; by this rubric it scores better if it carries one of the 8 signals.
- The **openers from line 31** map well onto Claude tips: "Nobody talks about [Claude feature]...", "I was completely wrong about [how I prompted]...", "The secret to [X] is...".
- **Opinion bomb** angle: "You're using Claude wrong", or "Stop writing long prompts". Contrarian claims about Claude habits are cheap to make and invite comments.
- **Revelation** angle: "wait, what?" facts, for example a feature most people never found, or a before/after on the same prompt. Reel 3's three-prompt snake test (DEC-10) is a revelation-plus-practical-value structure; keep the payoff ("same model, wildly different result") as the reveal.

**Script**
- Run every draft script through the **8-signal rubric**. Have Claude score it 0-100 and return `hook_sentence` and `virality_reason`. The prompt at highlights.py:42-61 is reusable almost verbatim if you change the task from "find highlights in a transcript" to "score this reel script and rewrite the opening line". Score for viral potential, not quality: that distinction is the useful part.
- The **"practical value" signal ranks last of 8** in this rubric. For a teaching channel, that means the tip alone does not carry a reel; it needs a hook, emotion or reveal wrapped around it. This matches the channel goal of fun over dry.
- **Never end mid-thought**: each reel must resolve its own promise.
- Generate about 2x candidate hooks and keep the best. This mirrors the code's 2x over-generation followed by a score cut.

**Editing**
- The **EMA smoothing idea (0.15 per frame)** is a reasonable reference if you ever auto-reframe a landscape recording of yourself. The current pipeline films vertically, so this is low value.
- The **"no captions"** gap confirms that caption styling has to come from elsewhere: the Remotion pipeline and other repos.

### Does not fit

- **The whole premise**: this repo mines highlights from long podcasts. Santa.claude scripts and records short originals, so there is no long source to mine.
- **Clip length 45-90 s**: tuned for podcast excerpts that need context. Reel 2 is 53.65 s, inside the band, but a tight tutorial reel has no reason to be held to a 45 s floor. Treat 20-44 s ("perfect standalone") as the target for single-tip reels.
- **Haar face tracking**: weak (frontal faces only, jitters, no scene cuts) and unnecessary when the camera is already vertical with the face framed.
- **Conflict/tension** as a signal: it assumes two speakers. For a solo creator it can only be staged, for example me against Claude's wrong answer, or "my friend said X".
- **Content-type classification**: decorative; nothing branches on it.
- **No editing grammar** (cuts, zooms, captions, music): nothing to copy for pacing.
