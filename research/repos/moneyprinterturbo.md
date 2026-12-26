# MoneyPrinterTurbo (harry0703) — research notes

Clone: `research/repos/src/moneyprinterturbo` (depth 1, read 2026-11-04). Code not run. Paths below are relative to the clone.

Coverage: the prompts, schema defaults, clip assembly, transitions, subtitle layout, audio mix, TTS rate and Whisper settings were read at the cited lines. The 3,000+ line `voice.py` and `material.py` were searched and read in the relevant parts, not line by line. Most of their length is provider plumbing (Edge, Azure, ElevenLabs, Fish, Pexels, Pixabay, Coverr, WaveSpeed and others).

## 1. What it does, and why it has 138K stars

You give it a topic. An LLM writes a short narration, a second LLM call turns that narration into 1-3 word English stock-footage search terms, and it downloads matching Pexels or Pixabay clips. It then voices the narration with TTS (Edge TTS by default, which is free), builds subtitles from TTS word boundaries or Whisper, adds random background music, and renders a 1080x1920 MP4 with MoviePy and ffmpeg. It ships a WebUI, an API and a CLI.

The moat is that it is the whole faceless-channel pipeline in one free, local, one-click tool, with free defaults: Edge TTS, free stock APIs, and almost any LLM provider (including Claude Code CLI, `app/services/llm.py:75`). The name sells the promise of passive income from faceless TikTok and Shorts accounts. Stars come from that pitch, the Chinese and English audience, Docker and Windows one-click packaging, and steady sponsor-backed maintenance. The craft is plain. The value is automation, not editing taste.

## 2. Concrete rules

### Script prompt (`app/services/llm.py:56-70`, assembled at `:875-908`)
- Writes the script for a subject, as a fixed number of paragraphs. The default is 1 paragraph (`app/models/schema.py`, `paragraph_number` default 1, range 1-10).
- Opens on the point, with no "welcome to this video" style intro (`:65`). This is the only hook rule in the repo.
- Plain text only: no markdown, no title, no "narrator:" or "voiceover:" labels (`:66-68`).
- Never refers to the prompt, the script itself, or how many paragraphs or lines it has (`:64`, `:69`).
- Answers in the subject's language (`:70`).
- Runtime context is appended after the rules: subject, paragraph count, optional language, and optional "Additional User Requirements" capped at 2,000 characters. A custom system prompt can be up to 8,000 characters (`:25-26`, `:893-906`).
- With the Claude Code CLI, the system prompt is replaced with "You are a concise copywriter..." and tools are disabled (`:75-78`, `:593`).

### Search-term prompt (`app/services/llm.py:1040-1100`; called from `app/services/task.py:392-396`)
- Returns a JSON array of strings and nothing else (`:1083`, `:1085`).
- Each term is 1-3 words and always includes the video's main subject (`:1084`).
- Terms must relate to the subject and be in English only, repeated at `:1100`.
- 5 terms by default. With "match materials to script" on, it asks for 8 terms in narration order, so earlier terms describe earlier visual moments (`:1050-1056`; `task.py:395`).

### Social metadata prompt (`app/services/llm.py:1291-1330`)
- Returns a JSON object with `title`, `caption` and `hashtags`. The title is described as "a catchy hook", and the caption must end with a call to action, with no hashtags inside it (`:1317-1318`).
- Instagram Reels: title up to 125 characters, caption up to 2,200, exactly 8 hashtags (`:1163`).

### Clips, cuts and timing
- Output is 1080x1920 for 9:16 (`schema.py` `VideoAspect.to_resolution`), 30 fps, 192k audio (`video.py:78-79`).
- Each clip is at most 5 s on screen (`video_clip_duration`, default 5, range 1-15; `schema.py:119`, `:267`). Longer clips are cut to their first `max_clip_duration` seconds (`video.py:1157-1158`). The limit applies to on-screen time after any speed change (`:1017-1022`).
- Total footage is the audio length plus 0.1 s (`video.py:83`, `:209-217`). Pictures follow the voice, never the other way round.
- Clip order is random by default (`VideoConcatMode.random`, `schema.py:117`). In random mode it spreads cuts across different source videos before reusing one (`video.py:231-290`).
- Stock search drops clips shorter than the clip duration and asks Pexels for the matching orientation, 20 results per page (`material.py:417-446`). Material under 480x480 is rejected, with a small tolerance for 478x850 (`video.py:84`, `:220-228`).
- Mismatched aspect ratios use cover (crop) by default. Still images get a slow zoom (`schema.py`, `video_fit_mode`, `image_motion`).

### Transitions (`video.py:1129-1155`, `app/services/utils/video_effects.py`)
- Default is none (`schema.py:118`).
- Options: FadeIn, FadeOut, SlideIn, SlideOut (from a random side, over black), ZoomIn, ZoomOut, or Shuffle, which picks one at random per clip.
- Fade and slide take at most 1 s (`video.py:1132`). Zoom runs over the whole clip, from 1.0x to 1.2x (`video_effects.py:81`, `:120-144`), a Ken Burns style push.

### Subtitles
- Font is `STHeitiMedium.ttc` (a CJK font), white `#FFFFFF`, black stroke 1.5, size 60 px on 1080 wide. No background box by default; a rounded box is optional (`schema.py:159-165`; `config.example.toml:836-845`).
- Lines wrap to 90% of video width and are centred (`video.py:1668`). Line breaks come from measured pixel width, not a word count (`video.py:1299-1450`). Cues are split at punctuation (`app/utils/utils.py:306`).
- Position defaults to bottom, with the box's bottom edge at 95% of the height (`video.py:1843-1844`). Other options: top at 5%, centre, `two_thirds_bottom` (one third down from the top, `:1847-1850`), and custom as a 0-100 percentage, default 70 (`schema.py:155`).
- Display mode is `sentence` by default, with `word_by_word` as an option. Animation is `none` by default, with `pop_spring` as an option: a damped spring scale, `1 - e^(-6p)·cos(2.5πp)`, clamped to 0.05-1.35 (`video.py:110-111`, `:132-143`; `schema.py:61-64`).
- Timing comes from Edge TTS word boundaries by default (`config.example.toml:578`; `task.py:668-707`). The other option is faster-whisper `large-v3` with beam 5, word timestamps and a VAD that cuts on silences of 500 ms (`subtitle.py:19`, `:80-83`). After Whisper, the cue text is corrected back to the script by Levenshtein similarity (`subtitle.py:204-240`; `task.py:718`).

### Audio
- Voice volume 1.0. Voice rate is 1.0 in the main schema and 1.2 in the audio and subtitle request models (`schema.py:135-136`, `:176-177`, `:203-204`). For Edge TTS the rate becomes a signed percentage, so 1.2 means "+20%" (`voice.py:1214-1231`).
- Background music is picked at random from a folder, at volume 0.2, looped to the video length and faded out over the last 3 s (`schema.py:137-139`; `video.py:888-910`, `:1932-1942`). No ducking: the music stays at 0.2 under the voice the whole time.

## 3. Fit for santa.claude (face-in-frame Claude tutorial reels, built in Remotion)

### Usable
- **Script rules worth copying into our script prompt:** start on the point with no greeting; plain spoken text only, no labels; never talk about the video itself ("in this video..."). They match DEC-1's line-one hook style.
- **Ordered visual cues:** the script-ordered search-term idea maps onto our timeline. Have the LLM output one ordered visual beat per narration chunk (terminal card, gameplay crop, screenshot), not stock-footage queries.
- **5 s maximum per b-roll shot,** with footage cut to the voice. A good ceiling for terminal or gameplay inserts between face shots.
- **Subtitle placement:** bottom 95% would cover the Instagram caption and UI. Their `two_thirds_bottom` and custom (around 70%) options confirm keeping captions in the upper-middle band. Use 90% width, centred, measured wrapping.
- **`pop_spring` caption pop:** the formula drops straight into Remotion (`spring()` or a custom easing), clamped to 1.35 at most. Use it on keyword words only.
- **Word-level timestamps plus script correction:** we already use faster-whisper. Snapping Whisper text back to the known script (Levenshtein) fixes misheard words like "Claude" and "/compact" in captions.
- **Music at 0.2 with a 3 s fade** is a sane default if music is ever rendered, but DEC-5 already adds music in Instagram.
- **Instagram metadata spec:** caption at most 2,200 characters, ending with a call to action, hashtags kept separate, 8 hashtags. Usable as a caption-writing prompt.

### Does not fit
- Faceless stock-footage montage, TTS voice and random clip order are the opposite of a face-in-frame personal channel. Random order and random music give no story.
- No real hook design beyond "skip the intro": no pattern interrupt, no retention beats, no payoff structure. Hook rules have to come from elsewhere.
- Random transitions (Shuffle, slides over black) and a constant 1.2x zoom on every clip look templated. Cut hard on a face channel.
- CJK default font, plain white text with a thin black stroke, and sentence-level captions clash with DEC-3 (Tanker and Satoshi, clay `#D97757`).
- Music never ducks under the voice; fine for TTS, weak for a real speaking voice.
- Voice +20% speed does not apply: we have a real voice at about 206 wpm.
