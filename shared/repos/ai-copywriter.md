# mikiarlo3/ai-copywriter (v1.6.0, MIT)

Cloned to `research/repos/src/ai-copywriter` (depth 1, 2026-11-04). No code run.

Files opened (all 12; `assets/banner.png` is the only binary, skipped):
`SKILL.md` (545 lines, the product), `README.md`, `AGENTS.md`, `references/linkedin-virality.md`, `references/strategic-blog-template.md`, `scripts/validate-package.py`, `.github/workflows/validate.yml`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `agents/openai.yaml`, `LICENSE`.

## 1. What it does, and the moat

A single Markdown agent skill (`SKILL.md`, ~8k tokens) with two jobs: write short-form copy (titles, descriptions, microcopy, subject lines, LinkedIn posts, strategic blog posts) and "humanize" any text by removing 33 numbered AI-writing patterns. Everything it writes must also pass the 33 patterns. The rest of the repo is packaging (plugin manifests, a validator that checks version sync and that patterns 1-33 exist, CI).

Moat: it is a fork of blader/humanizer (Wikipedia's "Signs of AI writing" list, kept unchanged) plus a copywriting layer from enso.bot/research. Others either clean prose or generate hype; this one does both, argues they are the same skill (hype words are the AI tells), and adds three things most prompt packs lack: a mandatory intake (ICP, category, story) before writing, a "story worth telling" test, and a hard no-fabrication rule. Every pick is justified by the reader's feeling at that moment, never by "punchier". (`README.md` "Why both jobs", `SKILL.md` COPYWRITING MODE)

## 2. Every concrete rule

### Core method (SKILL.md, "The two questions behind every line")
- Before writing, answer in order: (1) what is the person feeling the exact moment this reaches them; (2) the simplest kitchen-table way to explain it. Write both down before drafting.
- Feeling decides tone, length, order: a frustrated person needs the fix in the first three words; a skeptical one needs proof before adjectives; a curious one can be teased for one line, no longer.
- Simple = short common words, one thought per sentence, nothing to look up or reread. "The reader must never do any work."

### Intake (SKILL.md, "The intake")
- Ask in one batch for: ICP (role, situation, what they tried, their 11pm search query), category (the shelf the reader files you on; if "new category", ask what they will mistake it for), story (real moment, real numbers, real dialogue).
- Quality checks: can you name one ICP fact that would surprise a colleague; do you know table stakes vs. eyebrow-raising claims; can you write the 11pm query word for word. If not, keep asking. Never write around a gap.

### Story test (SKILL.md, "Making the story worth telling")
Four tests: a surprising number; a moment it almost failed; a belief that turned out wrong; would you tell it at dinner unprompted. Fails all four = not ready. Digging questions: what surprised you most, what did it cost before it worked, what did you delete/undo/regret, what do customers say verbatim. Boring-but-true beats interesting-but-invented.

### Reader moment per format (SKILL.md, "The feeling behind each format")
Headline: mid-scroll, half a second from gone, hunting for a reason to stop. Description: comparing three tabs, burned before. Error: task broke, maybe self-blaming. Empty state: new, afraid of doing it wrong. Subject line: deleting on reflex. LinkedIn: between meetings, wants "work that reads like gossip".

### Headlines / clickbait (SKILL.md, "Clickbait titles and headlines")
- Clickbait that works is a specific promise, not a trick.
- Lead with the sharpest concrete detail: number, name, outcome, contradiction.
- Curiosity gap only if the content closes it. "Withhold the answer, never the subject."
- Reader's words, not the industry's.
- Honest, specific, odd numbers ("17 minutes") over round or inflated ones.
- Banned title words: ultimate, game-changer, unlock, elevate, revolutionize, secrets, "you won't believe", "will blow your mind", "the one trick".
- Deliver 5-10 variants across angles (number, question, contradiction, outcome, named enemy, how-to) and a one-line pick justified by the reader's feeling.

### Short descriptions (SKILL.md)
First five words carry the benefit; don't spend them on the product name. Concrete nouns/verbs. One idea only. Budgets: meta ~155 chars, app store subtitle 30, one-liner = one breath aloud. Cut ideas to fit, don't compress into fragments.

### Microcopy (SKILL.md)
Buttons name the result ("Save draft", not "Submit"). Errors: what went wrong, then the fix, no blame. Empty states sell the first action. Destructive confirms state the consequence. Sentence case, no period on labels.

### Subject lines and hooks (SKILL.md)
Write to one person. Front-load the concrete word: mobile preview shows 30-40 characters. Lowercase-casual or plain-direct both work. No fake urgency, no fake familiarity ("quick question").

### LinkedIn (SKILL.md "LinkedIn posts"; evidence in `references/linkedin-virality.md`)
- First two lines are the whole game (all that shows before "see more"). Open mid-story with the most concrete detail. Hook must accurately preview the payoff; dwell time earned by withholding reads as bait.
- One portable claim the reader can repeat tomorrow, that makes the sharer look informed/practical/generous (social currency, Berger & Heath 2007).
- Recognizable audience beats broad reach.
- Energy from surprise, stakes, productive tension (Berger & Milkman 2012: high-arousal emotions like awe, anger, anxiety share more than sadness). No rage-bait. Test: would a reasonable professional be comfortable being associated with it?
- One story or stance per post; a specific moment beats an advice list.
- Short 1-2 line paragraphs allowed here only (scoped exception to pattern 31).
- Never invent a conversation or "a DM I got this morning"; fabricated vulnerability is a lie and an AI tell.
- End with a comment prompt that has intellectual content (a trade-off question). Never "Agree?", "Thoughts?", or ask to repost. No engagement pods.
- 0-3 hashtags at the bottom. Deliver 3-5 hook options plus one full post.
- No algorithm folklore: no golden hour, link penalty, or first-hour threshold. Virality is noisy (Goel et al. 2016); aim to be repeatedly useful to one community. Early genuine social signals do influence later viewers (Muchnik et al. 2013).

### Strategic blog posts (`references/strategic-blog-template.md`)
- Reader should feel, in order: old playbook broke, new one emerging, writer saw it first, can act now.
- Open with tension, not education. Contradiction (some are winning anyway) within the first five paragraphs, then preview the framework.
- 2-4 named phases; name the new model in 2-5 words and repeat it; 1-2 ground rules; 4-7 numbered strategies, each: change, why now, one company example explaining mechanism, operating lesson line.
- Sequence: observation, explanation, example, implication. "We" for observations, "you" for guidance.
- End: compress into one formula, turn it into one instruction, restrained optimistic last line. No generic CTA. 1,500-2,500 words.
- Avoid: "In today's rapidly changing world", ten examples where one works, claiming everything is dead, fake quotes, repeated self-promotion.

### Shareability (SKILL.md, "Copy that recruits its next reader")
Write lines people can repeat from memory an hour later; repeatable beats clever. Give social cover (surprising number, contrarian claim, the thing everyone thinks but nobody wrote). Every surface is acquisition. Never fake a share-me moment.

### Delivery and audit (SKILL.md, "Delivering copy", "Process and Output")
- Options not essays; lead with your pick; one line of commentary per variant max.
- Loop: draft, ask "what makes this obviously AI?" and "did I add any fact not in the source?", final.
- Copy audit questions: does the line meet the reader's feeling; could they repeat the promise after one read; would it survive alone on a billboard. Fail any = cut or rewrite.

### No-fabrication (SKILL.md "Your Task" step 3, COPYWRITING MODE)
No fact, name, number, date, quote or citation not supplied by the source or user. Opinions and stance are voice, not facts, and are allowed where personality fits.

### Voice (SKILL.md "Voice Calibration", "PERSONALITY AND SOUL")
- A writing sample outranks every style rule, including the em dash ban: match the author's sentence lengths, vocabulary, quirks; don't upgrade casual words.
- Sterile voiceless writing is as obvious as slop. Where voice fits: opinions, uncertainty, mixed feelings, humor, asides, uneven rhythm.

### The 33 banned patterns (SKILL.md, CONTENT through FILLER sections)
1. Significance inflation: stands as, testament, pivotal/crucial role, evolving landscape, setting the stage, indelible mark.
2. Notability name-dropping lists.
3. Tacked-on -ing clauses: highlighting, ensuring, showcasing, fostering.
4. Promo words: boasts, vibrant, rich, profound, nestled, groundbreaking, renowned, breathtaking, must-visit, stunning.
5. Vague attribution: experts argue, industry reports.
6. Formulaic "despite challenges... continues to thrive".
7. AI vocabulary: actually, additionally, align with, crucial, delve, enhance, fostering, garner, highlight, interplay, intricate, key (adj), landscape, pivotal, showcase, tapestry, testament, underscore, valuable, vibrant.
8. Copula avoidance: serves as / features / boasts instead of is / has.
9. "Not only X but Y", "it's not just X, it's Y", tailing negations like ", no guessing".
10. Forced groups of three.
11. Synonym cycling.
12. False ranges ("from X to Y" off-scale).
13. Passive voice, subjectless fragments ("No configuration needed").
14. Em and en dashes: hard ban (period, comma, colon, parentheses instead). Scan for them before shipping.
15. Bold overuse. 16. Bold-header bullet lists. 17. Title Case headings. 18. Emojis on headings/bullets. 19. Curly quotes.
20. Chatbot artifacts: I hope this helps, let me know, want me to.
21. Cutoff disclaimers and speculative gap-fill.
22. Sycophancy: great question.
23. Filler: in order to, due to the fact that, it is important to note.
24. Stacked hedging. 25. Generic upbeat endings ("the future looks bright").
26. Uniform hyphenation in predicate position.
27. Authority tropes: the real question is, at its core, fundamentally.
28. Signposting: let's dive in, here's what you need to know, let's break this down.
29. Heading then a line restating it.
30. Diff-anchored writing.
31. Staccato drama: runs of short punchy fragments.
32. Aphorism formulas: "X is the language of Y", "X becomes a trap".
33. Fake-candid openers: Honestly?, Look, Here's the thing, The thing is, Real talk.

Not tells on their own (DETECTION GUIDANCE): one em dash, one short emphatic sentence, "honestly" mid-sentence, polish. Look for clusters. Human signs to keep: odd specific detail, mixed feelings, era-bound slang, asides and self-corrections, varied sentence length.

## 3. What carries over to santa.claude, and what does not

### Carries over
- **Hooks (first 1-2 s of speech + on-screen text):** the LinkedIn "first two lines" rule maps to the reel's first seconds. Open mid-story with the sharpest concrete detail (a number, a result, a contradiction). Withhold the answer, never the subject: "I asked Claude for snake three ways, one died at frame 405" style, not "you won't believe this". The hook must preview a payoff the reel actually delivers.
- **Reader-moment question:** viewer is thumb-on-glass, half a second from swiping. Name that before each script. Curious viewers get one line of tease, no more.
- **Kitchen-table test** for every Claude feature taught: if the creator can't say it in plain words, the reel isn't ready.
- **Story test (4 checks)** as a gate for reel ideas; reel 3's snake test passes "surprising number" and "almost failed" naturally.
- **One idea per reel / one portable claim** the viewer can repeat to a friend. Good fit for the Split explainer layout (DEC-8).
- **Banned title words and §7/§28/§33 lists** apply to on-screen text and captions. Signposting ("let's dive in", "here's what you need to know") is especially common in teaching reels.
- **Flag:** pattern 33 lists "The thing is" as a fake-candid AI opener, and reel 1 opens with "The thing is, a lot of people around me use Claude" (DEC-1). Spoken by a real person on camera it reads as natural speech, not text slop, and the skill's own false-positive section says the word alone is not a tell. Worth knowing, not worth changing.
- **Caption:** first ~125 characters show before "more" on Instagram (same logic as the 30-40 char subject-line preview: front-load the concrete word). One idea, specific numbers, 0-3 hashtags at the bottom (rule is LinkedIn's, reasonable here).
- **CTA:** comment prompts with real content ("which prompt would you have written?") instead of "Thoughts?"/"Follow for more". No engagement bait or fake urgency.
- **No-fabrication:** never invent a DM, a viewer question, or a result Claude did not produce on screen.
- **Variants plus pick:** when generating hooks or cover titles, ask for 5-10 across angles (number, contradiction, outcome, named enemy, how-to) and pick by the viewer's feeling.
- **Voice calibration:** feed the user's own transcripts (reel 1/2) as the sample; the sample overrides the style rules, so casual speech quirks stay.
- **Share-ability:** "could they quote it to a friend an hour later" is a direct test for the reel's key line.

### Does not fit
- **Em dash hard ban and curly quotes:** irrelevant to spoken script; minor for captions (reasonable to follow there).
- **Pattern 31 (staccato drama):** reels run on short punchy spoken lines and on-screen text is fragments by nature. Treat as "don't make every line a punchline", not a ban.
- **Pattern 13 (subjectless fragments):** on-screen labels are fragments by design.
- **Strategic blog template:** wrong length and register (founder thesis, 2,000 words). Only the "observation, example, implication" loop and "name the thing so it repeats" survive.
- **Microcopy, meta descriptions, app store rules:** not relevant until the series app exists.
- **"Professional comfort" test and LinkedIn tone:** the channel is meant to be fun; mild chaos and jokes are fine. Keep the honesty rules, drop the professionalism filter.
- **Intake interview flow:** built for writing for a client. The creator already knows the ICP; use it as a checklist, not a questionnaire.
- **Anti-folklore stance on algorithms:** sound in principle, but the evidence is about LinkedIn and NYT sharing, not Instagram reels; no reel-specific data (retention curves, watch time) in the repo.
