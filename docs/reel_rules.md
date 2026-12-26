# santa.claude reel rules

The rules every reel follows, for scripts, filming, editing, captions, covers and posting. Built 2026-11-04 from 16 Instagram posts (11 reels watched frame by frame with transcripts, 5 carousels read slide by slide) and 10 GitHub repos over 250 stars, each read in full.

Sources live in `research/`: per-reel notes in `research/reels/<id>.md`, carousel notes in `research/reels/carousels.md`, per-repo notes in `research/repos/<name>.md`. Every hook template is in `research/hooks_library.md`.

Evidence tags: **[strong]** means several independent sources agree, or there is a measured result. **[some]** means one good source. **[folklore]** means unsourced numbers that everyone repeats; follow the rule but don't trust the number. Channel decisions (DEC-n in the table in section 11) win over this file when they conflict.

Notes in brackets name the source: reel ids like `DeJ8N6lIaLm`, or repo names.

---

## 0. The five rules that matter most

1. **The first 3 seconds decide everything.** Something moves on frame 0, the first spoken word comes within 0.5 s and is the subject, the claim is on screen by about 1.5 s, and the topic is clear before 3 s. [strong: every reel watched; claude-content-skills 8-point checklist; video-autopilot-kit gate S-C]
2. **Show the real thing, don't describe it.** Real Claude UI, real output, real numbers. The same hook got 522 views on a static card and 35,834 views typed live inside the real Claude app. [strong: claude-content-skills `virality`, `DaN_z9OuWxs`, `Db-zJhiuXP3`]
3. **Something changes on screen every 1.5-2.5 s**, and the pace comes from captions and cards as much as from cuts. [strong: 10 of 11 reels measured 4-6 changes per 10 s; video-autopilot-kit measured caption changes beating cuts in 7 of 7 reels]
4. **There is always an open question.** A numbered list, a visible progress counter, a re-hook line between beats, and the best item held for last. [strong: `De1_SdZt527`, `DfK4mPfNNPC`, `Db-zJhiuXP3`, `DbMZGRTNr7n`, carousel `DepZQzHD9YV`, claude-content-skills]
5. **One CTA, and stop right after it.** No outro; the reel loops. A comment-keyword CTA with a real freebie drove comments to 32-73% of likes in 6 of the 11 reels. [strong]

---

## 1. Hooks

### 1.1 Timing (frame numbers at 30 fps)
- Frame 0 is already moving: you mid-gesture, the camera pulling back, the laptop turning, the Claude UI typing. Never a black frame, fade-in, logo build or "hey guys". [strong: `Dd4BNXEPNLB` (12 of 15 visual hooks are motion), claude-content-skills, `DdhuZcMujn2`]
- First spoken word by frame 15 (0.5 s). It is the subject ("Claude...", "Your prompt...", "Most people..."), not a run-up word. [some: claude-content-skills checklist point 6]
- Hook text lands word by word around frames 36-48 (1.2-1.6 s), big and high contrast, synced to the voice. [some: claude-content-skills]
- Say the reel's title or topic within 2.5 s. [strong: `DdTqAFHz-Y0`, `DeJ8N6lIaLm`, `DfK4mPfNNPC`]
- First cut or new look by 2.0-2.5 s. [strong: `De0mgVbtXE-` (2.3 s), `DeJ8N6lIaLm` (2.7 s), `DbMZGRTNr7n` (2.7 s), video-autopilot-kit]
- In list reels, item 2 starts before 3 s so the viewer learns the format. [some: `DdFMe6fuzGA`, `DdhuZcMujn2`]
- Treat 0-10 s as one unit: hook (0-3 s), then a "lead" that carries the viewer to 10 s. [some: `De1_SdZt527`]

### 1.2 Three layers that never say the same words
Every hook stacks a **visual hook** (what moves), a **spoken hook** (first line) and a **text hook** (on screen). They support each other but are not copies: text that repeats the voice word for word does no work. [strong: marketingskills, claude-content-skills `on-screen-text-writer`, `Dd4BNXEPNLB`]
Reuse the core hook in three places: first spoken line, first on-screen text, first line of the Instagram caption. [some: video-autopilot-kit]

### 1.3 What a hook must do: clear, then curious
- **Clear:** the viewer knows the topic within 1-2 s.
- **Curious:** the right viewer wants the answer.
- Clear but obvious fails; clever but unclear fails. [some: carousel `De8I3VcjtKq`]
- Four ways a hook fails (carousel `De8I3VcjtKq`): **delay** (the topic arrives late), **irrelevance** (it's about the creator, not the viewer), **obvious** and **unclear**.
- Never open on a fact people already know ("drinking water is good for you"). Open on what changed. [strong: `Db-zJhiuXP3`, video-autopilot-kit]

### 1.4 The viewer is the main character
Frame the hook around the viewer's task or problem, with Claude as the vehicle. "Your Claude forgets everything? Type /clear" beats "Claude feature X" or "I tried Claude". Reels about "AI in general" or "me" flopped on a Claude account (claude-content-skills: "7 Claude tricks that feel illegal to know" got 335 views). [strong]

### 1.5 Hook families to rotate
Never use the same family twice in a row. Log which family each reel used, next to its likes (see section 9). Full templates are in `research/hooks_library.md`.

| Family | Template | santa.claude example |
|---|---|---|
| Comparison | "Smart vs dumb [X] when it comes to [Y]" | "Vague prompt vs good prompt: same game, 3 tries" |
| New reveal + contrast | "Everyone does [old]. It turns out [new] matters more" | "Everyone writes longer prompts. It turns out the first line decides it" |
| Insider knowledge | "Most people don't know you can [make Claude do X]" | "Most people don't know Claude can read your whole folder" |
| How-to + objection | "How to [outcome], even if [obstacle]" | "How to build a game with Claude, even if you've never coded" |
| Stakes / challenge | Person + goal + number or deadline + handicap | "Snake in 3 prompts. I don't touch the code." |
| Diagnosis | "The reason your [X] is [bad] is [one cause]" | "The reason Claude keeps forgetting is one setting" |
| Warning / mistake | "Stop doing [X]" / "Never [X] if you don't [Y]" | "Stop pasting your whole project into the chat" |
| Expertise compression | "[N months] of [X] in 60 seconds" | "6 months of Claude in 60 seconds" |
| Ranking | "Rating [X] so you don't waste [time/money]" | "Rating every Claude model so you don't waste your plan" |
| Promise | "If you [do B] every day, you'll [X], [Y] and [Z]" | "If you use /compact every session, Claude stays sharp" |
| Number list | "[N] [things] that'll always work" | "5 Claude settings that'll always work" |
| Result first / self-proving | Show the finished output, then "Claude made this" | Game running on frame 0, "3 prompts. That's it." |
| Something breaks | The thing on screen literally breaks | The snake game bot dying, freeze frame |

### 1.6 Visual hooks that suit a face-in-frame Claude channel (from `Dd4BNXEPNLB`)
- **Laptop turn (house signature):** hold the lid toward the camera, swivel it to reveal Claude's answer.
- **Camera pull-back:** phone almost on your face, yank back on the claim.
- **Quick zoom out:** start on one line of Claude's reply, snap out to you at the desk.
- **Slide into frame:** empty desk with Claude open, you step in mid-sentence.
- **Talk in front of the subject:** Claude UI behind you (Peek/Split layouts).
- **Timer countdown:** a visible clock for any challenge (fits the three-prompt test).
- **Split-screen whiteboard:** you on top, a sketch of what Claude is doing below.
- **One odd prop per reel, at most** (mug as a mic, a sticky note for the "context window").
- If you open on a confusing frame (extreme close-up, blur), resolve it within 0.5-1 s.

### 1.7 Self-aware humour
Undercut your own hype with a small clay tag: "...goes viral every time *almost". It keeps the fun tone and makes people read twice. [some: `DbMZGRTNr7n`] Tease, never lie: every promise in the hook gets paid off. [strong]

### 1.8 Banned openers
"Hey guys", "welcome back", "I'm [name]", "Today I'll show you", "Let's dive in", "Here's the thing", "The thing is", "Honestly?", "Real talk", "So basically". [strong: claude-content-skills humanizer, ai-copywriter, video-autopilot-kit `script_gate.py`, MoneyPrinterTurbo]
Note: reel 1 opened with "The thing is..." (DEC-1). Spoken naturally it was fine, but don't repeat it for future hooks.

---

## 2. Script

### 2.1 Structure
Default teaching arc for a 30-50 s reel (video-autopilot-kit 40 s arc + `De1_SdZt527` + `DaN_z9OuWxs`):

| Time | Beat | Job |
|---|---|---|
| 0-2.5 s | Hook | Result or claim, with motion. Proof on screen by 3 s. |
| 2.5-6 s | Lead | Name the method and its size: "It's called X. Three prompts." |
| 6-35 s | 2-3 value beats | One block per step: step card, demo, one key line. A re-hook line between beats. |
| last 8 s | Payoff | Best result last, a callback to the opening, one-line recap. |
| last 3 s | CTA | One action, then cut. |

- **Stakes:** give every reel a person (you), a goal, a number or deadline, and a handicap. That makes the viewer ask "is that even possible?" [some: `DfK4mPfNNPC`]
- **Name the obvious wrong answer before the real one:** "You'd think it's a better model. It's the first line of the prompt." [some: `DfK4mPfNNPC`, `Db-zJhiuXP3`]
- **Prove it:** a bold claim needs evidence on screen (real output, before/after, a number). For us the screen capture is the study. [strong: `Db-zJhiuXP3`, `DaN_z9OuWxs`, `De0mgVbtXE-`]
- **Rank the points:** second-strongest first, strongest last, rising in between. [strong: video-autopilot-kit, `DaN_z9OuWxs`, `DdTqAFHz-Y0`, claude-content-skills]
- **One reel, one idea.** [strong]
- **Every loop opened gets closed**, and the main question is answered only in the last third. [strong]
- Tell a tip alone and it won't carry a reel: a hook, an emotion or a reveal has to go around it. In Anil-matcha's viral-clip scoring, practical value ranks last of 8 signals. [some]

### 2.2 Re-hooks (every 4-15 s)
Put a one-line re-hook between value beats, roughly at 4, 9 and 15 s on a 30 s reel, or every 15-20 s on longer ones. [strong: claude-content-skills, carousel `DepZQzHD9YV`, `De1_SdZt527`, video-autopilot-kit]
Lines that work for us (full list of 30 in `research/hooks_library.md`):
- "But that's not the weird part."
- "This is the step most people skip."
- "Prompt 3 is where it broke."
- "Now pay attention to this part."
- "I know this sounds simple, but here's where people mess it up."
- "Remember the first prompt? This is where it matters."

### 2.3 Sentence-level writing
- **But / therefore, never "and then".** Each sentence joins the last through conflict (but, however, the problem is) or consequence (therefore, so, that's why). [some: `DbMZGRTNr7n`, from Kallaway's method]
- **Rhythm: long, short, long, short.** Drop short lines of 5 words or fewer between long ones: "Let's find out." "It broke." "Watch this." Each short line is a micro re-hook. [some: `De0mgVbtXE-`]
- **Specific beats vague:** "3 prompts", "40 seconds", "beat it at X", never "really good". Every number must be real. [strong]
- **Explain jargon in the same beat:** "context window, basically Claude's short-term memory". Three unexplained terms in a row is an exit point. [some: video-autopilot-kit]
- **Never talk about the video itself** ("in this video", "in this reel"). [some: MoneyPrinterTurbo, video-autopilot-kit]
- **Banned phrasing** in scripts, on-screen text and captions: "it's not X, it's Y" contrasts used as a crutch, forced groups of three, "Let that sink in", "The result?", "game-changer", "unlock", "ultimate", "you won't believe", "insane", AI words (delve, crucial, robust, landscape, tapestry). [strong: marketingskills `ai-tells.md`, ai-copywriter, claude-content-skills humanizer]
- **Three tests per line:** can the viewer picture it, can it be proven true or false, could another creator say it word for word? If the third is yes, rewrite. [some: marketingskills]
- **Spoken pace:** reel 1 ran at 206 wpm (3.44 words/s) after tight cuts. Script length = target seconds × 3.4. A 40 s reel is about 135 words. [measured, the table in section 11]
- **Cut the first draft by 20-25%**, and read it aloud. [strong: video-autopilot-kit, claude-content-skills]
- **Write the hook last**, once the body exists, so it doesn't overpromise. [some: video-autopilot-kit]
- **Say the search phrase aloud** ("how to use Claude Code"), because Instagram indexes transcripts. [some: claude-content-skills]

### 2.4 Signature
Pick one sign-off line and end every reel with it, in clay. Viewers learn to wait for it. [some: `DbMZGRTNr7n`, `De0mgVbtXE-` ("God bless you")]
**Our line: "And I will see you in the next one."** (chosen by the user, 2026-11-04). Say it straight after the CTA, as the last spoken words. Show it as a clay caption. Then cut, with no outro card, so the reel still loops.

### 2.5 Length
- Instagram Reels has no 26-44 s dead zone; 13-60 s is fine. [some: video-autopilot-kit measured two IG reels at 30-32 s performing normally]
- Teaching reels: aim for 30-45 s; 50-55 s only when the demo needs it (reel 2 was 53.65 s). [strong: several repos plus our reels]
- One-idea tips: 15-30 s.

---

## 3. Filming

- Same set, same light, same framing every reel, so viewers recognise "that guy". [some: `DdTqAFHz-Y0`; DEC-2 designed background]
- Bright light reads positive; the face is lit from the front. [some: `DdTqAFHz-Y0`]
- Use a clip-on mic. Bad audio loses people faster than bad video. [strong: `DdTqAFHz-Y0`, ai-video-generator-claude voice-mix rules]
- Start talking mid-gesture; gesture or point at where the card will appear. [strong: `DdFMe6fuzGA`, `DdhuZcMujn2`, `DaN_z9OuWxs`]
- If possible, shoot two framings (tight and wide) and alternate them every beat. It acts like a zoom cut without B-roll. [some: `DdFMe6fuzGA`]
- Raw resolution caps quality. Reel 1's raw was only 478x850, so shoot at full phone resolution. [measured, the table in section 11]

---

## 4. Editing (Remotion)

### 4.1 Pace
- A visual change (cut, punch-in, card, caption change, highlight) every 1.5-2.5 s. Never hold a bare face shot more than about 4 s, and never leave a still card up more than 5 s without slow motion on it. [strong]
- Cut every pause and breath; keep only dialogue. On tutorial voice, use 0.3-0.5 s silence padding so it doesn't sound robotic. [strong: `DdTqAFHz-Y0`, `DeJ8N6lIaLm`, video-autopilot-kit]
- Jump cuts with punch-ins and punch-outs on one locked camera give motion without B-roll. [some: `DdTqAFHz-Y0`]
- On terminal or Claude-UI segments, drive the pace with cards and captions (one card per action, changing every 0.6-0.8 s), not hard cuts. [some: video-autopilot-kit measured AI-tool reels at 52-75 caption lines a minute]
- Every element has low idle motion: slow push-in 100% to 103% over 3-4 s on cards. Two frames 1 s apart should never look identical. [strong]
- Slow, fast, slow: a calmer hook line, a fast demo, a calmer payoff and CTA. [some]
- One deliberate break per reel: 0.3 s of silence or a freeze before the key number or reveal. [some: video-autopilot-kit]

### 4.2 Layout with the face
- The face stays in frame (channel rule). Graphics sit over or beside it (Peek and Split layouts, DEC-7/8), never a full-screen faceless cut. The faceless reels studied (`De1_SdZt527`, `DfK4mPfNNPC`) supply the graphics ideas, not the format. [channel decision]
- For explainers: graphic in the top ~55%, face in a rounded card in the bottom ~33%. Punch to a full-screen face every 8-15 s to reset attention. [some: `Db-zJhiuXP3`]
- Screen or UI cards cover 70-85% of the frame with the face visible at the edges. Put recordings in a frame with clay padding, rounded corners and a shadow, never full-bleed. [some: `DaN_z9OuWxs`, video-autopilot-kit]
- One focal element per shot: the card and the caption don't compete. [some: `DdFMe6fuzGA`]

### 4.3 Progress devices (use one in every multi-part reel)
- A numbered list with empty slots that fills in, a "Prompt 1/3" counter, or a segmented progress bar. [strong: `Dd4BNXEPNLB`, `De1_SdZt527`, `DeJ8N6lIaLm`, `DfK4mPfNNPC`, `Db-zJhiuXP3`, `DbMZGRTNr7n`, carousel `DepZQzHD9YV`]
- Keep one recurring "map" (ring, stack, list) and return to it at each step, lighting the active item. [some: `DfK4mPfNNPC`, `Db-zJhiuXP3`]
- Chapter cards (near-black, Tanker, "1. Name") for reels with 2 or more points. [some: `DbMZGRTNr7n`]
- Shift the background or colour for the final act (dark to light, or a clay wash) to signal the payoff. [some: `Db-zJhiuXP3`, `DfK4mPfNNPC`]

### 4.4 Zooms and motion
- A zoom finishes before the voice says its target word: zoom start = word onset − zoom duration (0.35-0.5 s) − 0.2 s. Underlines and counters start on the word itself. [some: video-autopilot-kit]
- Zoom about 1.5x on UI. Hold 0.8-2 s after each action. At most one zoom per 3-4 s. Always ease-in-out, never linear. [some: video-autopilot-kit]
- Zoom punch (5-10% scale and snap back, with an impact SFX): 3-4 per reel at most. [some]
- Effects only on a tagged event (promise, proof, state change, reveal, payoff). A clean hold after every 3 effects. Never the same effect twice in a row. [some: video-autopilot-kit]
- Staggered entrances 2.4-3 frames apart; each element animates opacity plus a 24 px rise. Text animates in and out over 6-12 frames, then holds still at least 0.5 s. [some: video-autopilot-kit]
- Hero number: count up with ease-out-expo over about 1.8 s, a 1.00 to 1.06 pop on landing, then a short glow. [some: video-autopilot-kit]
- Cut on the voiceover word, leading by about 10 frames. Audio can lead a visual cut by 2-4 frames (J-cut). [some: claude-content-skills, ai-video-generator-claude]
- Fast-forward loading or Claude "thinking" at 4-20x, or cut it. Never leave a spinner at 1x. [some: video-autopilot-kit]

### 4.5 Proof markup
- Red or clay hand-drawn circles and arrows on the exact line or button. [strong: `DaN_z9OuWxs`, `De0mgVbtXE-`]
- Every number goes on screen as its own big tag. Ears miss numbers; eyes catch them. [strong: `DfK4mPfNNPC`, video-autopilot-kit]
- Before and after in the same reel, then "See?". [some: `De0mgVbtXE-`]
- A literal icon or UI element for each concrete noun as it's said. [some: `DfK4mPfNNPC`, `DbMZGRTNr7n`]
- One meme insert per section at most, for the joke beat. [some: `DbMZGRTNr7n`]

---

## 5. Captions and on-screen text

- **Two layers:** (a) a section title or headline per beat, bold sans with one italic serif accent word, and (b) spoken captions. Plus number tags. Three layers maximum. [strong: `Db-zJhiuXP3`, `DfK4mPfNNPC`, carousel `De8I3VcjtKq`, video-autopilot-kit]
- **Spoken captions:** 1-4 words per chunk, word-synced to whisper timestamps, white, heavy weight. One key word per line in clay `#D97757`. [strong: 9 of 11 reels]
- Keep text white first: at most 2 accent colours, and colour only the payoff word, never a whole sentence. [some: video-autopilot-kit]
- The caption band never moves within a reel. Keep it beside or below the face, never over it. [strong]
- **Safe zone (1080x1920):** Instagram covers the top 220 px, the bottom 420 px and 130 px on the right of the lower half; the editor keeps captions and faces above y 1500. Beyond that, keep text out of the top ~12-15% and bottom ~20-25%. Captions sit at 55-70% of frame height; hooks and titles in the upper-centre. Check every layout against a 900x1400 centred box. The repos disagree on exact numbers; this band satisfies all of them. [folklore numbers, consistent direction]
- Headline per beat: 7 words at most, written as a headline, not a transcript. [some: claude-content-skills]
- **Mute pass:** read the on-screen text with sound off. If the reel doesn't make sense, rewrite. [strong]
- Put the title or promise in the upper third for the first 2-10 s, then drop it once the first point starts. [strong: `DaN_z9OuWxs`, `DdTqAFHz-Y0`, `Db-zJhiuXP3`]
- A credibility label in the first second when there is one ("uses Claude daily", a real stat) with a hand-drawn arrow. [some: `De0mgVbtXE-`]
- Don't end a caption line on "the", "and" or "to". [some: video-autopilot-kit]
- Snap whisper captions back to the script, so "Claude", "/compact" and "MCP" are spelled right. [some: MoneyPrinterTurbo]
- Optional style for keywords: a small script lead-in over a big glowing keyword. [some: `DdFMe6fuzGA`]
- At most ~40% of captions animated; 1-2 strong pops per reel; plain spoken captions get no entrance animation. [some: video-autopilot-kit, marketingskills]

---

## 6. Sound

- **SFX palette, one fixed job each, used the same way in every reel** (so it reads as style, not noise). Fixed for the channel on 2026-11-04; the user delegated the choice. Store the files once in `engine/public/sfx/` and reuse them. [strong: `DdFMe6fuzGA`, `DdhuZcMujn2`, video-autopilot-kit]
  - `thud.wav` (bass impact): frame 0, on the hook word
  - `whoosh.wav`: zooms and scene or background changes (400-500 ms, peak on the motion frame)
  - `click.wav` / `tick.wav`: every typed prompt or terminal keystroke
  - `pop.wav`: text or card appearing
  - `rise.wav`: the 1 s before every payoff (Claude's output appearing, the game running)
  - ding (to add, `ding.wav`): the CTA and the Follow pill flip
  - a meme sting (to add): the joke beat, at most once per reel
- SFX within ±50 ms of their trigger frame. [some]
- Levels baked in the render: voice −6 to −12 dB, SFX −12 to −18 dB (impact about −12, whoosh −15, UI click −18). Master −14 LUFS, −1 dBTP. [some: video-autopilot-kit, ai-video-generator-claude]
- Voice chain: high-pass at 80 Hz, small presence lift at 3-5 kHz, de-ess, no reverb. [some: ai-video-generator-claude]
- Music is added in Instagram (DEC-5). Keep it low there, and skip it on SFX-heavy reels so the cues land. Every finished reel comes with a song suggestion from the `music` command.

---

## 7. Ending and CTA

- **One CTA per reel**: comment a keyword, save, share, or follow. Two CTAs means zero. [strong]
- **Comment keyword + real freebie** (the prompt, the CLAUDE.md, the game file) when there is something to send. Show the comment being typed, and put the same keyword in the caption's first line. Drove comments to 32-73% of likes in 6 of 11 reels and 3.5x likes on the Claude carousel. [strong] Never offer something that doesn't get sent.
- **Save CTA** for reference reels: "Save this before your next Claude session". [some: `De1_SdZt527`, carousel `De616YLEcJ2`]
- **Share CTA** names who to send it to: "Send this to the friend who still copy-pastes into ChatGPT". [some: `DfK4mPfNNPC`, carousel `DepZQzHD9YV`]
- **Follow CTA** tied to a series promise: "Follow for prompt 4". [some: `DbMZGRTNr7n`, `DdTqAFHz-Y0` "Part 1"]
- Give the reason before the ask; the reason does more work than the ask. [some: claude-content-skills `cta-writer`]
- One-line recap mantra just before the CTA (the line people save or share). [some: `DfK4mPfNNPC`]
- No outro. Cut straight after the CTA, and make the last frame match the first pose or framing, so the reel loops. [strong: 8 of 11 reels]

---

## 8. Instagram post

- **Caption line 1 is a second hook** (about 125 characters show before "more"), with the comment keyword in it. [strong]
- Then 2-4 short lines of value: the steps or prompts as a list, so the post itself is worth saving. [strong: `DaN_z9OuWxs`, `De1_SdZt527`]
- If the CTA is in the video, keep the caption short. [some: video-autopilot-kit]
- Hashtags: 5 (user preference, told 2026-11-03).
- Cover: 3-5 words, readable at 150 px wide, clear of the top 12% and bottom 20%, same family look as the last 8 covers (DEC-9). [some: claude-content-skills]
- Mark multi-part reels "Part 1" in the caption. [some: `DdTqAFHz-Y0`]
- AI tool news: post within 24-48 h of a release. Comparison titles ("A vs B") are favoured. [folklore]

---

## 9. Measure and iterate

- After each post, log the hook family, the visual hook, length, CTA type, and 3 s hold / views / likes / comments / saves / shares.
- Read the retention graph: a drop around 3 s is a hook problem, around 12 s a middle problem, at the end a CTA problem. [some: claude-content-skills `analytics-readout`]
- Change one thing per reel and judge it on 3 s retention, not likes. [strong: claude-content-skills, marketingskills]
- Judge against our own median: about 2-3x the median is a spike. [some]
- Model the format of winners, never the words. [strong]

---

## 10. Pre-render checklist (run on every reel)

- [ ] Frame 0 moves and shows something recognisable (you mid-gesture, the Claude UI).
- [ ] First spoken word by 0.5 s, and it is the subject.
- [ ] Hook text on screen by about 1.5 s; the topic is clear by 3 s.
- [ ] The hook is about the viewer's task, not "me" or "AI".
- [ ] Visual, spoken and text hooks don't repeat each other word for word.
- [ ] First cut or new look by 2.5 s.
- [ ] Proof on screen within 3 s of the first claim.
- [ ] A progress device if the reel has more than one point.
- [ ] A re-hook line between every two value beats.
- [ ] Best item last.
- [ ] Nothing is static for more than 2.5 s (sample the render at 12 fps; no frozen stretch while the voice talks).
- [ ] Captions word-synced, one clay keyword per line, in the safe zone, never over the face.
- [ ] The mute pass makes sense.
- [ ] SFX on their fixed jobs only; a riser before the payoff.
- [ ] No banned openers or AI phrasing.
- [ ] One CTA; the reel cuts right after it and loops.
- [ ] Caption line 1 = second hook + keyword; 5 hashtags; cover rendered (DEC-9).

---

## Repos read (all over 250 stars)

| Repo | Stars | Moat in one line |
|---|---|---|
| Ootto-AI/claude-content-skills | 358 | First-party frame-level data from a Claude-tutorial Instagram account (262 posts): the 8-point hook checklist and the 522 vs 35,834 views pair. A lead magnet for Ootto. |
| rediumvex/ai-video-generator-claude | 453 | Timestamped prompt discipline for Seedance AI video; 12 hook patterns; voice-mix numbers. All numbers unsourced. |
| Anil-matcha/AI-Youtube-Shorts-Generator | 5754 | Readable 8-signal virality scoring prompt (hook, emotional peak, opinion bomb, revelation, conflict, quotable line, story peak, practical value). Sells MuAPI. |
| SaarD00/AI-Youtube-Shorts-Generator | 269 | Faceless Gemini factory: Hook > Context > Mechanism > Twist > Outro, disbelief beat in scene 2, literal visuals. |
| mikiarlo3/ai-copywriter | 1238 | Fork of blader/humanizer: 33 AI-writing patterns plus hype-word bans and a "dinner story" test. |
| coreyhaines31/marketingskills | 58381 | First broad marketing skill pack for coding agents; the AI-tells blacklist; three-layer video hook; on-ramp rule. |
| zubair-trabzada/ai-marketing-claude | 2854 | Packaging for agencies: a 30 s ad skeleton and standard copy frameworks. Unsourced numbers. |
| LeoYeAI/openclaw-marketing-skills | 1053 | Near-verbatim copy of marketingskills plus live-data skills; 0-2-5-25-30 s reel template. |
| Hao0321/video-autopilot-kit | 2252 | Editing taste turned into gates with thresholds and evidence grades; measured caption-driven pacing; teaching-short arc; software-demo zoom grammar. |
| harry0703/MoneyPrinterTurbo | 138448 | One-click faceless pipeline; plain editing; no-intro script rule; spring caption pop. |

The Liamrjohnston/hook-master-skill repo from carousel `De8I3VcjtKq` has 26 stars, so it was below the filter and was not read.

---

## 11. Channel decisions

Cited as DEC-n above and in the reel scripts. A decision wins over a rule when they conflict.

| Id | Decision |
|---|---|
| DEC-1 | Reel 1 opens on its strongest line, not on the recorded "Hi guys" |
| DEC-2 | Replace the room with a designed clay background (cutout matte). Slow on CPU, about 35 frames a minute |
| DEC-3 | Look: clay `#D97757`, near-black `#17100B`, Tanker for display, Satoshi for body |
| DEC-5 | Music is added in Instagram, not in the render |
| DEC-7, DEC-8 | Peek and Split layouts. Superseded by DEC-14 |
| DEC-9 | Every reel ships with a cover; text and face stay inside y 285 to 1635 (the 3:4 grid crop) |
| DEC-10 | Reel 3 compares one giant prompt with four small ones on the same snake game |
| DEC-11 | This file is the rulebook for every script and edit |
| DEC-12 | Sign-off: "And I will see you in the next one." |
| DEC-13 | Strong hooks ship as Trial Reels: same body, different first 3 seconds, judged at 72 h on 3 s hold |
| DEC-14 | Rotate full face, graphic with a face box, and full-screen graphic. Something changes at least every 3 s. A progress device (stopwatch, checklist) stays on screen |
| DEC-15 | The creator's own wording beats a rewrite that sounds too technical |
| DEC-16 | Record each reel in one continuous take |
| DEC-17 | Reel 5 kept the real room for speed. Open question for later reels: tidy front-lit room or clay matte |

Measured: tight-cut speaking pace is about 206 words a minute (3.44 words a second).
