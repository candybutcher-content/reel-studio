# SaarD00/AI-Youtube-Shorts-Generator ("AutoShorts AI")

Cloned 2026-11-04 (depth 1) to `research/repos/src/saard00-shorts`. Code not run.

Files opened in full: README.md, main.py, daily_pipeline.py, modules/brain.py, composer.py, audio.py, asset_manager.py, metadata_generator.py, notneededaudio.py. Scanned for content rules (all infra, no creative rules beyond what is cited): modules/publisher.py, uploader.py, test-audi.py, test.py (empty), upload.py, upload_scheduled.py, authorize_youtube.py, webapp.py, templates/*.html, .github/workflows/generate-short.yml, issue templates, .claude/hooks + settings, Dockerfile, docker-compose.yml, setup_vm.sh, .env.example, requirements.txt, CONTRIBUTING/CODE_OF_CONDUCT/SECURITY. Binaries: assets/avatar/avatars.mp4, one PNG.

## 1. What it does, and the moat

Fully automated faceless Shorts factory: Gemini picks a "did you know" topic, writes an 8-9 scene JSON script, edge-tts narrates each scene, Pexels supplies two portrait stock clips per scene, ffmpeg stitches with xfade transitions, a mascot clip is dropped into middle scenes, and it can auto-upload to YouTube daily via cron or GitHub Actions. Default language is pt-BR.

Moat (thin): the "Dual-Visual" idea, two stock clips per sentence so the picture changes mid-sentence, plus random avatar injection for brand identity. Everything else (Gemini script, TTS, Pexels, ffmpeg) is standard. Most of the repo is plumbing: retries, upload quotas, web UI, Docker. There are no captions at all; CONTRIBUTING lists auto-captions as a wished-for feature.

## 2. Concrete rules

### Hook and topic
- Topic prompt asks for one specific, viral "Did you know" fact or fun/intriguing news item. (`modules/brain.py`, `get_trending_topic`)
- Active prompt: scene 1 is the Hook; no further hook definition. (`modules/brain.py`)
- Older commented-out prompt: Scene 1 is "a mind-blowing statement or paradox"; grab attention immediately. Example hook: "something IMPOSSIBLE has just been detected." (`modules/brain.py`, commented block)
- Example scene 1 in active prompt pairs a specific number/date with a surprising effect ("fourteen wolves ... changed the rivers"), and scene 2 immediately acknowledges disbelief ("It sounds impossible, but ... simple math"). (`modules/brain.py`)

### Script structure
- Flow: Hook -> Context -> Mechanism (how it works) -> Twist -> Outro. (`modules/brain.py`; README calls it Hook -> Context -> Mechanism -> Twist)
- 8-9 scenes; one sentence per scene. (`modules/brain.py`)
- Strictly 3rd person ("Scientists found..."); old prompt explicitly bans "I" and "You". (`modules/brain.py`)
- Tone: engaging, fast-paced, logical, "No fluff." (`modules/brain.py`)
- Old prompt: cinematic, high-stakes, slightly exaggerated; use power words (colossal over big, terrifying over scary); Vox/NatGeo vibe but faster. (`modules/brain.py`, commented)
- Old prompt beat map: 1 hook; 2-3 mystery (why strange, dangerous or important); 4-7 climax, the "Wait, what?" moment; 8-9 mic drop, a haunting thought or powerful conclusion. (`modules/brain.py`, commented)
- Each scene carries a `mood` tag (intriguing, educational, ominous, mystery), not used downstream. (`modules/brain.py`)

### Word counts and duration
- Old prompt: total read time 40-50 seconds for 8-9 scenes, i.e. roughly 5 s per scene. (`modules/brain.py`, commented)
- Scene length = its audio length; video is trimmed to audio. (`modules/composer.py`, `modules/audio.py`)

### Voice and pacing
- edge-tts at rate +10% "for engagement". Default voice en-US-AvaNeural, pt-BR-FranciscaNeural for Portuguese. (`modules/audio.py`, `main.py`)
- Older Bark path: strip "...", em and en dashes because they cause gasps and hesitation; trim trailing silence (-50 dB) and boost volume 1.5x. (`modules/notneededaudio.py`)
- 0.5 s acrossfade between scene audio. (`modules/composer.py`)

### Visuals and editing
- Every scene gets two clips: visual_1 matches the start of the sentence, visual_2 the end or a reaction/context; the cut lands at the 50% point of the scene. (`modules/brain.py`, `modules/composer.py`)
- Visuals must be strictly literal: "economy crashed" means a red stock chart, not "sad man". (`modules/brain.py`)
- Old prompt: simple broad nouns, avoid complex actions or specific people. (`modules/brain.py`, commented)
- Stock search: portrait only, clips at least 4 s, random pick from top 5, fall back to the last word of the query. (`modules/asset_manager.py`)
- Transitions between every scene: random of fade, diagbr, diagtl, 0.5 s. (`modules/composer.py`)
- Mascot/avatar loop replaces stock in two random middle scenes, never the hook or the last scene. (`modules/composer.py`)
- Output 1080x1920, 30 fps, H.264 yuv420p, faststart. (`modules/composer.py`)

### Captions
- None. No on-screen text is rendered anywhere. (`modules/composer.py`; CONTRIBUTING.MD)

### Title, description, CTA
- English metadata: title under 80 chars, curiosity-driven, no punctuation spam; description 2-3 sentences then #Shorts; 8-12 lowercase tags. (`modules/brain.py`, `generate_metadata`)
- Portuguese metadata: title max 60 chars, open with a strong emoji (shock, fire, skull), use curiosity/shock/surprise triggers; description must have a call to action and #Shorts #Viral #FYP #ForYou; 15-20 tags. (`modules/metadata_generator.py`)
- Outro scene exists in the flow but has no defined CTA content. (`modules/brain.py`)
- Cadence: 2 uploads per day, daily 09:00 cron. (`daily_pipeline.py`, `upload_scheduled.py`, `.github/workflows/generate-short.yml`)

## 3. Fit for a face-in-frame Claude tutorial channel

Usable:
- Hook -> Context -> Mechanism -> Twist -> Outro maps well to a tutorial: hook = surprising result, context = the problem, mechanism = the prompt/feature, twist = the unexpected outcome or gotcha.
- Scene 2 pattern: name the viewer's disbelief right after the hook ("sounds impossible, but...").
- Specific numbers in the hook beat vague claims.
- One idea per sentence, about 5 s each, 40-50 s total; this matches reel 2's 53.65 s.
- Change the picture mid-sentence: for us, cut between face and screen/terminal card at the sentence midpoint rather than at sentence boundaries.
- Literal visuals: show the actual Claude screen or output the line describes, not a metaphor.
- Mascot cutaway in middle scenes only, never on the hook or ending: same rule applies to any B-roll replacing the face.
- Write scripts without "..." and dashes if any line is ever TTS or read off a teleprompter.
- Title under about 60-80 chars, curiosity-led; description ends with a call to action.

Does not fit:
- 3rd-person, no "I/You" rule: the channel is first-person, face-in-frame, talking to "you".
- Faceless TTS voice at +10%, stock footage, random xfade wipes: generic and against the designed look (DEC-2, DEC-3).
- Cinematic doom tone and power-word exaggeration: too dramatic for a fun Claude channel.
- No captions: our reels need them; the repo offers nothing here.
- Emoji-led clickbait titles and #Viral #FYP tag spam: Instagram-irrelevant and low-signal.
- Two-a-day automated volume: wrong model for hand-edited reels.
