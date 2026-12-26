# ai-marketing-claude (zubair-trabzada, ~2854 stars)

Cloned 2026-11-04 to `research/repos/src/ai-marketing-claude` (depth 1). Every file opened, all 37: README, LICENSE, .gitignore, requirements.txt, banner.svg, install.sh, uninstall.sh, market/SKILL.md, agents/ (5), skills/ (14 SKILL.md), scripts/ (4 .py), templates/ (6 .md). No code was run.

## 1. What it does, and the moat

- It is a pack of Claude Code skills (`/market <cmd>`) made entirely of prompt files: 15 SKILL.md files and 5 subagent .md files. Its four stdlib-only Python helpers scrape a page, scan competitors, sketch a calendar and render a PDF.
- The flagship `/market audit <url>` runs 5 subagents in parallel over a website and returns a weighted 0-100 marketing score plus a list of fixes.
- Who it is for: the README says agency builders and solopreneurs "who want to sell marketing services" (README.md). It ends by pushing a paid Skool community, so the repo works as a lead magnet for that.
- The moat is mostly packaging, not insight. It gives you one-command install, a scored report you can hand to a client (PDF with gauges), and cross-skill chaining (each skill reads `BRAND-VOICE.md`, `COMPETITOR-REPORT.md` etc. if present). Its content is the standard copywriting canon (PAS, AIDA, BAB, 4U) restated as checklists. Very little of it is about video, and there is no data or measurement behind any number.
- Weakness to note: benchmark figures (CPA, open rates, "odd numbers outperform even") are stated with no sources. Treat them as folklore.

## 2. Rules relevant to short-form video, captions and social

### Hooks
- The first line, or the first 3 seconds of a video, decides whether people read or scroll (skills/market-social/SKILL.md, Phase 3).
- Instagram hook formulas (skills/market-social/SKILL.md 3.1): "Save this for later"; "I tested [X] for [time]. Results inside."; "The [topic] nobody talks about:"; "POV: You just discovered [benefit]"; "[Number] signs you're [problem] (and how to fix it)"; "My exact [framework] for [result]:"; "Before vs after [transformation]"; "What [audience] gets wrong about [topic]:".
- TikTok first-3-second hooks (same file): "Wait, you're still doing [old way]?"; "Here's the [topic] hack nobody showed you"; "If you're a [audience], watch this"; "The #1 reason your [thing] isn't working"; "Story time: [setup]"; "Replying to @[comment]"; "[Industry] secrets they don't want you to know".
- More hooks in scripts/social_calendar.py (HOOK_FORMULAS): Instagram has "POV: You finally {desired outcome}", "I turned {input} into {impressive output}. Here's how:", "If you're struggling with {problem}, try this". TikTok has "Wait for it... (transformation reveal)", "I can't believe {surprising thing} actually works", "Day {X} of {challenge/series}".
- Educational pillar guidance for TikTok: 60-90 s talking head or screen recording, with the hook in the first 2 seconds (scripts/social_calendar.py, CONTENT_PILLARS.educational).
- LinkedIn and X hooks you can port to spoken openers: "Stop [common practice]. Start [better alternative].", "I analyzed [X] and found [surprising pattern]", "Unpopular opinion:", "[Topic] isn't what you think it is." (skills/market-social/SKILL.md).

### Video script structure
- TikTok ad script (skills/market-ads/SKILL.md 2.4): 0-3 s hook, 3-10 s problem shown visually, 10-20 s solution with a quick demo, 20-25 s proof (testimonial, number, result), 25-30 s CTA.
- TikTok creative principles (same section): the hook comes immediately; a native look beats polish; use trending sounds; add text overlays for sound-off viewing; face-to-camera beats product-only; keep it fast with jump cuts; 9-15 s is optimal for ads.
- Reels length: 15-60 s (skills/market-social/SKILL.md 2.2). The repurpose template says a 60-90 s Reel summary (templates/content-calendar.md). The two files disagree.
- Story-driven frame from email (skills/market-emails/SKILL.md 2.2): hook (story or surprising fact), then bridge to the viewer's situation, then the lesson, then one CTA. This maps cleanly onto a 30-45 s reel.
- One email, one job: one idea, one CTA, one desired action. The file calls breaking this the number one cause of low clicks (skills/market-emails/SKILL.md 2.1). Applied to reels, that means one Claude trick per reel.
- Show the input and output, framed as a transformation, using the Before/After formula and the "Wait for it" reveal (skills/market-social 8.1; scripts/social_calendar.py).

### Copy frameworks (headline and caption first line)
- PAS, AIDA, Before-After-Bridge and 4U (useful, ultra-specific, unique, urgent), each with a fill-in headline (skills/market-copy/SKILL.md 2.2). 4U also scores value props (skills/market-landing/SKILL.md, Section 2).
- Headline score: clarity, specificity, relevance, differentiation and emotion, each 0-10. There is also a 5-second test: would a newcomer get it at once (skills/market-copy/SKILL.md 2.1)?
- Copy rubric: clarity, persuasion, specificity, emotion and action, each 0-10, totalling /50 (skills/market-copy/SKILL.md 2.3). Clarity test: could a 12-year-old understand it?
- Specific beats vague: use numbers, outcomes and timeframes. A specific count like "11,847" beats "10,000+" (skills/market-landing/SKILL.md, Section 3).
- Feature-to-benefit: say what the feature does for the user (skills/market-landing/SKILL.md, Section 4).
- Curiosity ad angle: "The [industry] secret that [result] (most [audience] miss this)" (skills/market-ads/SKILL.md 2.2). There are 10 ad angles: pain, social proof, before/after, objection, urgency, curiosity, direct benefit, comparison, testimonial, how-to.

### Captions and hashtags
- Instagram caption length is 100-200 words in the calendar template (skills/market-social/SKILL.md 7.1). The launch template is shorter: hook line, problem (1-2 sentences), solution (1-2), results, offer, "Link in bio" (skills/market-launch/SKILL.md, Step 5).
- Hashtags are tiered by tag size: 3-5 niche (<100K posts), 3-5 medium (100K-1M), 2-3 broad (1M+), plus 1 branded. Instagram total is 5-15, in the caption or first comment (skills/market-social/SKILL.md 4.1). The launch template says 15-20 instead (market-launch). The files contradict each other.
- End about 30% of posts with an open question: "Drop it below", "Agree or disagree?", "Which one are you? A/B/C" (skills/market-social/SKILL.md 5.1).
- Preview text matters as much as the subject line (skills/market-emails/SKILL.md 2.3). The caption equivalent is the first line before "more".

### CTA
- Value over action ("Get My Report" not "Submit"). Use first person ("Start My..."), reduce risk, be specific, and add urgency only when it is real (skills/market-copy/SKILL.md 3.2; skills/market-landing/SKILL.md, Section 6).
- CTA strength ladder: weak is Submit / Click Here / Learn More; medium is Sign Up / Get Started; strong is specific and first-person (skills/market-landing/SKILL.md).
- One primary CTA. Competing CTAs leak attention (skills/market-funnel/SKILL.md 2.2; skills/market-ads/SKILL.md 4.3).
- "A reply is worth 10x a click": ask a reply-style question (templates/email-welcome.md, Email 5). Comments are the reel equivalent.
- No manipulative dark patterns (agents/market-conversion.md).

### Calendar, cadence and mix
- Pillar mix: 40% educational, 20% behind-the-scenes, 15% social proof, 15% engagement, 10% promotional (skills/market-social/SKILL.md 2.1). The template and script swap BTS and engagement to 15/20 (templates/content-calendar.md; scripts/social_calendar.py).
- Instagram format mix: carousels 35%, Reels 30%, single image 15%, Stories 15%, Live 5% (skills/market-social/SKILL.md 2.2).
- Instagram cadence: 4-7 feed posts or reels a week plus daily Stories, minimum 3 a week. Best times are 11am-1pm and 7-9pm (scripts/social_calendar.py POSTING_FREQUENCY). These are unsourced.
- Each pillar appears at least 6 times a month. Never promo two days running. Engagement posts every 2-3 days. Leave flexible slots for trends (skills/market-social/SKILL.md 7.2).
- Weekly rhythm: Monday educational, Tuesday engagement, Wednesday educational, Thursday BTS or proof, Friday shareable tip or myth-bust, weekend optional reshare (templates/content-calendar.md).
- Evergreen formats: Tutorial Reel, Before/After, Myth vs Reality, This vs That, POV, Day in the Life, Reaction (skills/market-social/SKILL.md 8.1).
- Trend adaptation: spot the format, find your angle, ship within 24-48 h, add your own value, tag it (skills/market-social/SKILL.md 8.2).
- 1-to-10 repurposing: one source piece becomes a carousel, Reel, Story, Short, quote post and so on, spread over 14 days, with an "in case you missed it" reshare on day 14 (skills/market-social/SKILL.md 6.1-6.2).

### Series and launch tactics
- Build the audience before the thing you launch exists. Most conversions happen on days 3-7, not day 1. Ship at 80% quality (skills/market-launch/SKILL.md, Step 9).
- Teaser, then reveal, then social proof, then launch, then objection handling, then a deadline (templates/email-launch.md).
- Brand voice: score formal-casual, serious-playful, technical-simple and reserved-bold, 1-10 each. Write an "our voice IS / IS NOT" chart. Copy samples teach voice better than descriptions (skills/market-brand/SKILL.md).

### Scoring rubrics worth stealing
- Each dimension scores 0-10, with anchored bands written out (9-10 / 7-8 / 5-6 / 3-4 / 0-2) (agents/market-content.md). This anchor style suits a reel-script grader.
- A/B hypothesis form: "If we [change], then [metric] will [improve] because [reason]" (agents/market-conversion.md). Test priority order: audience, offer, concept, headline, body, CTA. Change one variable at a time (skills/market-ads/SKILL.md 5.2).

## 3. Fit for a Claude tutorial reel channel

What carries over:
- The hook formulas above, rephrased for Claude: "You're still pasting the whole file into Claude?" (old way), "I tested 3 prompts on Claude. Results inside." (matches reel 3's DEC-10 three-prompt snake test), "POV: you just found /rewind", and "The Claude setting nobody talks about".
- The 30 s hook, problem, demo, proof, CTA skeleton. Proof means the visible output (the game running, the score), which suits screen inserts with the face in frame.
- One reel, one trick, one CTA, from the one-job rule.
- Before/After and "wait for it" reveals as the default shape for a prompt comparison. Myth vs Reality and This vs That suit tool-comparison reels like reel 2.
- Text overlays for sound-off viewing, a native look over polish, face-to-camera, and jump cuts. All of these match the current Remotion style.
- Comment-bait closing questions ("which prompt would you have written?") and reply-style CTAs over "follow for more".
- Specificity: real numbers on screen ("3 prompts, 1 snake game, 40 s").
- The voice chart idea: write a short IS / IS NOT for santa.claude, for example playful not cringe, clear not dumbed down.
- A light rhythm instead of a strict calendar: mostly teaching, some behind-the-scenes (how the reel was made with Claude), occasional engagement posts.
- Anchored 0-10 rubrics as a template for a self-check on scripts: hook clarity, specificity, single idea, visual proof, CTA.

What does not fit:
- Anything about websites, SEO, funnels, pricing pages, proposals, PDF reports or ad budgets. That is about 80% of the repo.
- Revenue framing ("tie everything to revenue"). This channel optimises for watch time and follows, and has nothing to sell yet (the app is deferred until after 10 reels).
- Promotional and social-proof pillars (15% + 10%). There is no product or testimonials yet.
- Urgency and scarcity tactics, countdowns, "X spots left". These are off-brand for a teaching channel.
- Cadence numbers (4-7 a week, best posting times) and engagement benchmarks. They are unsourced, so trust the channel's own Instagram insights instead.
- The hashtag tier counts. They contradict each other inside the repo (5-15 vs 15-20) and are dated advice for Reels reach.
- 100-200-word captions. The skill's own launch template uses short captions, and short fits reels better.
- Carousel-heavy format mix (35% carousels). The channel is reels-first.
- LinkedIn, X and email specifics, apart from the transferable structures noted above.
