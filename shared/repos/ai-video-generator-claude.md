# rediumvex/ai-video-generator-claude — deep read

Cloned 2026-11-04 (depth 1) to `research/repos/src/ai-video-generator-claude`. No code was run.

## File tree (all 13 files opened and read in full)

```
LICENSE                              (MIT, Roman Knox 2026)
README.md
install.py                           (copies skills/ into a Claude skills dir; macOS/Linux only)
skills/01-viral-hook/SKILL.md
skills/02-saas-launch/SKILL.md
skills/03-personal-brand/SKILL.md
skills/04-course-promo/SKILL.md
skills/05-faceless-channel/SKILL.md
skills/06-luxury-aesthetic/SKILL.md
skills/07-before-after/SKILL.md
skills/08-testimonial-story/SKILL.md
skills/09-ai-avatar/SKILL.md
skills/10-podcast-visual/SKILL.md
```

No references folder, no examples folder, no scripts beyond `install.py`. Everything substantive lives in the 10 SKILL.md files. Paths below are relative to the repo root.

---

## 1. What it does, and the moat

Ten Claude skills that turn a one-line idea ("10s SaaS launch, dark UI") into a 15–25-line, second-by-second text prompt for **Seedance 2.0 on Higgsfield**, an AI text/image-to-video model (4–15 s clips, 720p, up to 9 images + 3 videos + 3 audio refs). Every skill follows one template: input specs, a "2-second hook" pattern table, camera move library, lighting presets, a 4-layer sound stack, platform notes, 3–5 example prompts, and a "prompt rules" list. The output is a *generation prompt*, not an edit plan for filmed footage.

**Why it was made / moat:** the author (Roman Knox, @theromanknox, claims 300K+ IG followers) presents it as his personal production pipeline, and the repo also funnels people to his Skool community and other skills (README.md). The useful differentiator is not data or tooling. It is the **habit of writing every visual and sound event against a timestamp**, plus vocabulary (Kelvin values, camera speeds, "specify what is absent"). No code, no analytics, no measured results, no retention data. It has 453 stars because it is a free, copy-paste skill pack from an influencer. Nothing in it was tested against a baseline.

---

## 2. Every concrete rule, by category

### 2a. Attention timeline and retention

- 0–2 s is "the gate"; 2–5 s confirms the hook; 5–15 s is where payoffs land; 15 s+ is a "retention cliff", and most viral videos run under 15 s. (skills/01-viral-hook/SKILL.md)
- 80%+ completion is claimed to get 2–3x reach. (01-viral-hook)
- The hook must land by: TikTok 1.5 s, Reels 2 s ("slightly more patient"), Shorts 2–3 s. (01-viral-hook; repeated in 07-before-after)
- Reels: avoid fast cuts in the first 3 s, claimed because "Instagram's algorithm penalizes early swipe-away". (05-faceless-channel, platform rules)
- Reels audience is said to weight aesthetic polish and colour grading more than TikTok. (01-viral-hook)
- Loop: make the last frame mirror the first frame (same angle, light and subject position), with the last 0.5 s of motion carrying into the replay. (01-viral-hook, TikTok)
- "Never let the screen rest": every second needs motion from the camera, the subject or both. (05-faceless-channel, Three Laws)
- "The first frame is the thumbnail": the opening shot has to work as a still. (05-faceless-channel)
- Never show the same environment from the same angle twice in one video. (05-faceless-channel, Cinematic B-Roll)
- Never let static text sit on a static background for more than 2 s. A quote held longer than 3 s needs motion or imagery with it. (08-testimonial-story, rule 2)
- One dominant visual per scene. Complexity comes from sequencing shots, not from cramming one frame. (10-podcast-visual, rule 4)
- "Write the pause": for every described motion, describe a stillness too, and don't cut away during a speaker's pause. (10-podcast-visual, rule 5 and Pause Visualization)
- End on the payoff and hold it at least 0.5 s, because it is the "dopamine delivery frame". (07-before-after, rule 8)
- Hold the shot: if a push-in takes 3 s, budget 5 s so there are 2 s of settled frame. (06-luxury-aesthetic, rule 7)
- Detail density scales with length: in 2–4 s, one moment; in 6–10 s, one beat (hook, then hold); in 15–30 s, a full arc. (09-ai-avatar, rule 8)
- Should work on mute. Test: can a viewer who can't hear it get the emotional content within 5 s? (10-podcast-visual, rule 8; the course-promo hook "must work without sound", 04-course-promo)

### 2b. Hook patterns (all listed)

**12 patterns in 4 families** (skills/01-viral-hook/SKILL.md):
1. Pattern Interrupt
   - Physics Break: 0–0.8 s shows the normal expectation, 0.8–2 s breaks it, with no music.
   - Scale Warp: a familiar object at an impossible size.
   - Color Bomb: the frame starts greyscale, one element saturates at 1.2 s and the colour bleeds out over 0.8 s on a bass hit.
2. Curiosity Gap
   - Obscured Subject: show only the hands; never show the whole object inside the hook.
   - Reaction Before Action: 2 s of a shocked face with no context, then a gasp and silence.
   - Countdown Tension: 3-2-1 with cuts, then 0.5 s of black; the reveal comes later.
3. Dopamine Trigger
   - Satisfying Motion: ASMR macro shot at 0.5x speed.
   - Before-After Flash: 0.8 s of "before", a hard cut or wipe, then "after", with a whoosh and impact.
   - Kinetic Typography: 3–5 words slam in one at a time on the beat, with micro screen-shake.
4. Primal Attention
   - Eye Contact: the eyes snap open at 0.6 s and lock to the lens.
   - Sudden Movement: 1 s of calm, then something enters fast.
   - Silence Then Sound: 1.5 s of total silence, then an explosive sound on a hard cut.

**Voice hook** (01-viral-hook sound table): a provocative 3–5-word statement in the first 1.5 s, starting at 0.0 s, with "no intro, no greeting". In 03-personal-brand ("Voice-First Hook") it is 5–8 words, no "hey guys", close mic, and "the voice IS the hook", so the visual can stay simple.

**SaaS hooks** (02-saas-launch):
- Problem Flash: 6 pain shots at 0.3 s each (1.8 s total), then a hard cut to black and the product in clean light.
- Impossible UI.
- One-Click Magic: slow approach to a button, the click at 1.5 s, and everything transforms.
- Speed Flex: fields populate in 0.1 s each, with a counter showing "tasks complete in 3 seconds".

**Personal brand hooks** (03-personal-brand):
- The Gaze: looks off-camera, then snaps to the lens at 1 s.
- The Environment.
- The Action: caught mid-task, not acknowledging the camera.
- The Walk: towards camera, footsteps at 2 per second, music at 1.5 s.

**Course promo hooks** (04-course-promo):
- Knowledge Gap: split screen of the wrong way and the right way.
- Transformation Promise.
- Exclusive Access.
- Social Proof Flash: 4–6 result cards at 12 frames each.
- Authority Reveal.
- Relatable Struggle: a blinking cursor or a blank spreadsheet, frozen just before the breakthrough.
- Construction rule: if you can't describe the hook shot in one sentence a stranger would understand, it is not specific enough.

**Faceless hooks** (05-faceless-channel):
- Visual Metaphor.
- Data Reveal: a counter spins and freezes on a shocking number.
- Satisfying Loop.
- Impossible Scene.
- Rule: name which pattern you used.

**Luxury hooks** (06-luxury-aesthetic): Slow Reveal (0.3x pull-back), Material Close-Up, Negative Space (subject fills 15–20% of the frame), Reflection, Shadow Entrance (shadow fills 80% of the frame).

**Before/after hooks** (07-before-after):
- Flash Compare: alternate before and after twice within 1.5 s.
- Slow Morph: start on "after", morph back to "before", then forward again.
- Destruction-to-Beauty: hold the chaos 0.5 s, then a trigger gesture.
- Timeline Collapse: the whole journey time-lapsed into 2 s, then freeze.

**Testimonial hooks** (08-testimonial-story): Result First (count 0 → 347% in 1.2 s, resolve at 1.5 s, then the face), Emotion Capture, Number Impact (category word, 0.5 s pause, the number slams in with a 2 px shake), Contrast Story.

**Avatar hooks** (09-ai-avatar):
- Glitch-to-Perfect: clean by 1.5 s.
- Digital Birth: forms in under 2 s.
- Style Morph: 4 styles at 0.4 s each.
- Fourth Wall Break: starts in media res, as if resuming a conversation, with no preamble.

**Podcast hooks** (10-podcast-visual):
- Quote Impact: the most provocative line as large text before the audio, held 1.5 s.
- Reaction Shot: the speaker at peak expression before any context.
- Visual Metaphor.
- Sound Wave Art.

### 2c. Scripting / structure

- Course promo arc: Hook (tension/curiosity) → Evidence (authority/social proof) → Transformation (future state) → CTA (one step). (04-course-promo)
- Before writing, fill a checklist covering target viewer's pain in one sentence, the single promise "Go from X to Y in Z time", one CTA verb, and any urgency. (04-course-promo)
- State the emotional target in each section ("The viewer should feel: …"). (04-course-promo, rule 1)
  - The opposite rule appears in 07-before-after, rule 7: describe the conditions that produce the emotion, not the emotion itself. The repo contradicts itself here.
- Specificity is credibility: "$12K to $31K MRR in 11 weeks" beats "doubled my revenue". (08-testimonial-story, rule 3)
- Lead with the result, then the person. (08-testimonial-story, rule 1; "result first, emotion second, person third" in its intro)
- Avoid the "endorsement pose": a direct-to-camera smile reciting scripted praise reads as an ad. Aim for slightly off-camera, genuine and specific. (08-testimonial-story, rule 8)
- SaaS: show the UI doing things, not someone explaining it, and never show a flat screenshot; always add depth or motion. (02-saas-launch)
- Problem → solution split, with timers on each side ("47 minutes → 3 seconds"). (02-saas-launch, Example 3)
- One transformation per clip; stacked reveals dilute each other. (07-before-after, rule 10)
- Tie each transition to a physical cause (a gesture, an object passing the lens, a camera move finishing). (07-before-after, rule 4)
- Describe both states with equal specificity, or the contrast collapses. (07-before-after, rule 2)
- Hard cut at 50–60% of the runtime for maximum build-up. (07-before-after, Hard Cut)
- Pick out the single most quotable sentence as the visual anchor, and the 2–3 emphasis words that become visual events (a push-in, a text scale, a light shift). (10-podcast-visual)
- Ban abstract quality words ("beautiful", "stunning", "premium", "luxury"); describe the specific material, light and motion instead. (05-faceless-channel, rule 10; 06-luxury-aesthetic, rule 10)
- Prompt length sweet spot is 120–250 words per generation. (04-course-promo)
- Put the hook first, because models weight the opening of the prompt. (09-ai-avatar, rule 7)

### 2d. Editing, pacing and cuts

- Edit cadence: narration-first cuts on narration beats, music-first cuts on a kick, snare or phrase boundary. (05-faceless-channel)
- J-cut style: audio crossfade first, then the visual cut 2–4 frames later. (05-faceless-channel, Narration-First)
- Speed match: slow speakers (under 3 syllables per second) get long holds; normal speakers are 3–5 per second; fast speakers (5+ per second) get an implied cut rhythm and layered planes. (10-podcast-visual)
- Montage: 3–7 shots at 1–2 s each, alternating face and metric, every cut on a beat; match-cut face to face on the eye-line and metric to metric on number position. (08-testimonial-story, Montage Proof)
- Knowledge montage: 8–12 moments at 1–2 s each, one LUT throughout, with motion coming from the cuts rather than the camera. (04-course-promo, Template C)
- Feature speed run: 4 shots at 0.5 s each, cut to drum hits, speed ramping from 1.5x to 3x. (02-saas-launch, Example 2)
- Speed ramp: 0.1x slow motion, then a hard snap to 3x on the bass drop. (01-viral-hook, Example 5)
- Wipes take 0.3–0.8 s. Direction carries meaning: left→right is progress, bottom→top is growth, diagonal is energy. (07-before-after)
- Morph dissolve takes 0.8 s; avoid it when the two states differ heavily in colour, because the midpoint goes muddy. (07-before-after)
- Hide transitions inside motion (object match, an orbit passing behind the subject). "Use the transition to hide effort, not to show off." (07-before-after, rule 9)
- CTA is always a hard cut, because soft fades are claimed to reduce click-through. (04-course-promo, rule 2)
- Video length by platform: Reels/TikTok 6–10 s, YouTube pre-roll 10–15 s, FB feed 8–12 s. (04-course-promo, rule 3)
- Ambient Aesthetic style: never cut under 3 s. (05-faceless-channel)
- Luxury: hold shots "longer than comfortable"; one camera move per shot at most; no whip pans. (06-luxury-aesthetic). The other skills say the opposite, so this is style-specific.

### 2e. Camera (the parts that carry over to filmed footage)

- Slow push-in, called "the most powerful personal brand camera move": 4 ft over 6 s, invisible for 0–2 s, intimacy peaks at 4–6 s. (03-personal-brand)
- Documentary feel: the camera lags 0.3 s behind the subject and focus hunts occasionally. (03-personal-brand)
- Fast hook moves: snap zoom 0.3 s, whip pan 0.5 s with overshoot, drop 0.4 s, dutch snap 30° in 0.3 s. (01-viral-hook)
- Crash zoom to punctuate a statistic. "The breathe": 0.5% drift plus a slight zoom makes a still feel alive. "The linger": arrive and hold 2 s. (05-faceless-channel)
- A micro push-in of 1% zoom over 3 s on the key quote, "imperceptible but felt". (08-testimonial-story, Example 1)
- Composition: 9:16 subject at eye height in the upper third, with the lower third left free for type. (10-podcast-visual)
- Rule of thirds, eyes on the upper third line. (09-ai-avatar)
- Locked-off reads as authority, a push-in as intimacy, a low angle as power, a slight handheld wobble as authenticity. (09-ai-avatar, rule 5)
- Every camera move gets a rate word ("imperceptible", "slow", "medium", "rapid") or a number. (05-faceless-channel, rule 4; 06-luxury-aesthetic, rule 3)

### 2f. Lighting and colour

- Name the colour temperature of every source in Kelvin. (05-faceless-channel rules 3 and 9; 06-luxury-aesthetic rule 4; 07-before-after rule 3)
- Cool (5000K+) for analytical or revelatory content, warm (under 3200K) for intimate or vulnerable content, mixed for conflict. (10-podcast-visual, rule 6)
- Before/after contrast: before at 5000K flat fluorescent and desaturated, after at 3200K golden and saturated; chaos→order, empty→full. (07-before-after)
- Power Portrait: key at 45° slightly above the eyes, Rembrandt triangle, shadow side at 30%, rim light, 3500K. (03-personal-brand)
- Creator Workshop: practicals in frame (desk lamp, monitor glow, LED), each at a different temperature, the "working at 2am" look. (03-personal-brand)
- Interview: key at 45°, 3200–4000K, fill 1.5–2 stops under and slightly cooler (4500K), background 1 stop darker. (08-testimonial-story)
- Always a catchlight in the eyes; avoid flat frontal light. (09-ai-avatar)
- Text white on dark; "never reverse", because dark-on-light reads poorly. (08-testimonial-story)

### 2g. Sound

- "Sound is 50% of the hook." (README.md; "50% of emotional weight" in 07-before-after)
- 4-layer stack: base (ambient or silence), impact (hits, whooshes, clicks on visual beats), music (enters after 1–2 s), voice. (01-viral-hook)
- Silence-then-drop: 1.5 s near-silence, then an 808 hit on the cut, music on beat 2. Glitch: 0.3 s at 0.8 s. (01-viral-hook)
- A sound for every UI action: click (short, no reverb), page swoosh 0.3 s panned in the direction of travel, loading cascade 0.5 s, two-note ascending chime for success, low 0.2 s tone for errors, 1 s "data waterfall". (02-saas-launch)
- SaaS music: 90–110 BPM, no vocals, filter sweep or bass drop on reveals. (02-saas-launch)
- Voiceover at 140 words per minute, music at −18 dB under the voice, one breath between key statements. (04-course-promo)
- Narration-first: music at 10–15% under the voice, swelling to 30% at breaks, with no vocals and no strong melody in the music. Music-first: 60–70% with no voice, ducked to 25% under the voice. Risers before scene changes. (05-faceless-channel)
- Voice mix: voice at −6 dB, high-pass at 80 Hz, presence boost at 3–5 kHz, de-ess, no reverb, music bed at −18 to −20 dB. Test: every word is understandable without effort. (08-testimonial-story)
- Raise the ambient bed +3 dB as the emotional peak approaches. A second instrument enters at the key quote. (08-testimonial-story)
- Sync audio onset to the transition frame, stated explicitly. (07-before-after, rule 5)
- On the CTA: one transient hit on the cut, then silence so the text can be read. (04-course-promo, Example 4)

### 2h. On-screen text

- At most 15 words per screen. Reading time is words ÷ 3 seconds. Attribution appears 1 s after the quote settles. (08-testimonial-story)
- Dramatic word-by-word: 0.5–0.8 s per word, final phrase held longer and bigger, a soft click per word. (08-testimonial-story)
- Count-up numbers: ease-in-out over 1.5–2.5 s; for big numbers, count only the last 20%; the unit is smaller and sits top-right. Result numbers are 2x the size of labels. (08-testimonial-story)
- Kinetic type: heavy weights only. Verbs get thrust, nouns get scale, punctuation gets a pause. Key words get scale, colour, a hold or a shake. (10-podcast-visual)
- Lower-third quote: 10–12 words max, chosen for impact rather than as a transcript. (10-podcast-visual)
- Burned-in captions: centre-bottom, about 20% above the bottom edge, bold white sans with an outline or dark bar, word or phrase sync. (10-podcast-visual)
- Safe zones disagree across files:
  - TikTok/Reels: key elements in the top 60%, with the bottom 40% covered by UI (05-faceless-channel).
  - Elsewhere: centre 80% (01-viral-hook), bottom 20% obscured (07-before-after), top and bottom 15% obscured (05-faceless-channel rule 8).
- One type family; the speaker ID is the same family in a lighter weight. (10-podcast-visual)
- Specify what is absent ("no text", "no other objects"). (06-luxury-aesthetic, rule 2)

### 2i. CTA and ending

- Exactly one CTA verb (register, buy, apply, watch, join). (04-course-promo)
- The CTA is a hard cut to a plain background, with the text held for a stated duration. (04-course-promo, rule 2 and skeleton)
- "End on identity": the last 5–10 s show name, handle, show and episode, because this is "the conversion moment". (10-podcast-visual, rule 9)
- The final frame is a "commitment device": product in context, a face plus the result, or an aggregate proof number. Never a generic CTA graphic. (08-testimonial-story, rule 7)
  - This conflicts with 04-course-promo, which ends on a CTA card.
- Example closing lines: "full episode linked in bio" (10-podcast-visual); "Register Free — Link in Bio" (04-course-promo).
- Reels cover frame must work as a still in the grid; for before/after, use the "after" hero frame. (01-viral-hook; 07-before-after)

---

## 3. Data claims and where they come from

| Claim | File | Source given |
|---|---|---|
| First 2 s decide whether "50% bounce or 90% stay" | README.md, 01-viral-hook | None |
| 80%+ completion → 2–3x algorithmic reach | 01-viral-hook | None |
| Most viral videos are under 15 s; retention cliff at 15 s+ | 01-viral-hook | None |
| Sound is 50% of the hook / of the emotional weight | README.md, 07-before-after | None |
| Instagram penalises early swipe-away, so avoid fast cuts in the first 3 s | 05-faceless-channel | None |
| Soft fades reduce click-through, so the CTA is a hard cut | 04-course-promo | None |
| Transformation content is the "highest-engagement format" | 07-before-after | None |
| Prompts over about 250 words make the model ignore later instructions | 04-course-promo | None (plausible model-behaviour observation) |
| Author has 300K+ followers and this is his real pipeline | README.md | Self-reported |

Every number is asserted without a study, dataset, sample or link. The example numbers in prompts (2,400 students, 312%, 4.2M views) are placeholders, not results. Treat all of it as one creator's heuristics.

---

## 4. Fit for santa.claude (face-in-frame, fun Claude tutorial reels)

### Directly usable

1. **Voice hook at 0.0 s.** The first spoken words are the hook: 3–8 words, no greeting, no "hey guys" (01, 03). This matches DEC-1, which opens on a spoken line.
2. **Timestamp everything.** Write the storyboard as a per-second beat sheet (visual, text, SFX), the way every example prompt is written. This works as a spec format for our Remotion compositions.
3. **Hook families to rotate:**
   - Reaction Before Action: the creator's face reacting before showing what Claude did.
   - Obscured Subject: hide the result until later.
   - Relatable Struggle: a blank prompt box, a broken output.
   - Knowledge Gap split: wrong prompt vs right prompt, which suits the reel 3 vague vs simple snake test.
   - Result First / Number Impact: "3 prompts, 1 game" before the face.
   - Speed Flex: something done in N seconds.
4. **Show the UI doing things, not a narrator explaining; never a flat screenshot.** Add depth or a push-in (02). This applies to the terminal cards and gameplay in Reel3.
5. **Problem → solution with a visible timer or counter** ("47 min → 3 s") for workflow tips (02, Example 3).
6. **UI sound library:** click, swoosh panned in the direction of travel, success chime, error tone, cascade (02). Cheap and fits terminal and chat animations. Needs to stay consistent with DEC-5 (music added in Instagram, not in the render); SFX in the render is still fine.
7. **Voice mix numbers:** voice at −6 dB, high-pass 80 Hz, presence 3–5 kHz, de-ess, any bed at −18 to −20 dB (08). Direct targets for the pipeline's voice.wav.
8. **J-cut:** audio leads the visual cut by 2–4 frames (05).
9. **Micro push-ins on the face:** 1% over 3 s on the key line (08), or a slow push across a talking segment (03). Easy in Remotion and adds motion on locked-off phone footage ("never let the screen rest").
10. **Emphasis words → visual events:** choose 2–3 words per reel to get a scale, zoom or SFX hit (10).
11. **Text rules:** at most 15 words per screen; reading time = words ÷ 3 s; heavy weights; white on dark; captions about 20% above the bottom; key content in the upper 60% for Reels UI (05, 08, 10).
12. **Specificity is credibility:** use exact numbers and named outcomes in scripts ("went from 40 to 400 lines in one prompt") rather than "way better" (08).
13. **Avoid the endorsement pose:** scripted direct-to-camera praise reads as an ad. This supports keeping it fun and natural rather than pitchy (08).
14. **One reveal per reel, held at least 0.5 s** on the payoff frame, which doubles as a cover candidate (07, 09). Ties to DEC-9 (cover).
15. **End on identity:** handle plus one CTA verb, cut hard, text in silence so it can be read (04, 10).
16. **Loop end-frame to first-frame** for replays (01).
17. **One-sentence hook test:** if a stranger couldn't get the hook shot from one sentence, rewrite it (04).

### Does not fit

- **The core purpose:** these are prompts for an AI video generator (Seedance/Higgsfield). We film a real face and edit in Remotion. All the `@material` reference syntax, input limits, uncanny-valley, avatar and render-fidelity advice (09) is irrelevant.
- **Faceless rules** (05, "never describe a human face") are the opposite of our format.
- **Luxury pacing** (06: 0.1–0.3x camera, no whip pans, "hold longer than comfortable") cuts against a fun, fast tutorial channel.
- **Cinematic lighting recipes** (Rembrandt, Kelvin per source, volumetric haze) mostly don't apply to phone footage with a designed background (DEC-2). Only "catchlight in the eyes" and "avoid flat frontal light" are worth keeping if we reshoot.
- **15 s hard ceiling:** our reels are around 50 s (reel 2 is 53.65 s) because tutorials need room. The 2 s gate still applies; the overall length rule does not.
- **Trending audio via `@audio1`:** music is added in Instagram (DEC-5).
- **Ad and course funnel material** (urgency, "48 hours", star ratings, testimonial montage, enrolment CTA) is for paid promos, not an educational creator channel.
- **Internal contradictions** to resolve before borrowing:
  - safe zones (15% vs 20% vs 40% bottom)
  - "state the emotion" vs "describe the conditions, not the emotion"
  - end on a CTA card vs never end on a CTA graphic
- **Unsourced numbers:** don't quote the 50%/90%, 2–3x reach or "Instagram penalises early swipes" claims as fact in our own planning docs.

Side note: `install.py` targets Claude Desktop paths on macOS/Linux and exits on Windows. It is irrelevant to us, and it was not run.
