# coreyhaines31/marketingskills

Cloned 2026-11-04 (depth 1) to `research/repos/src/marketingskills`. 817 files, 50 skills in `skills/<name>/SKILL.md` (16.5K lines of SKILL.md), each with `references/` and `evals/evals.json`. Plus `tools/` (integration guides for partner/neutral tools), `docs/`, `scripts/`, validators, a 156K `VERSIONS.md` changelog. No code was run.

## 1. What it is, and the moat

A library of Markdown "agent skills" (Agent Skills spec) for marketing work: CRO, copywriting, SEO, ads, email, social, video, pricing, launch, etc. Every skill first reads a shared `product-marketing` context file, then applies frameworks. Works in Claude Code, Codex, Cursor.

Why it was made: lead generation for Corey Haines's businesses (Conversion Factory agency, Swipe Files newsletter, AI Marketing Training, Magister, Founding Marketing book; README links all of them) and funded by "Verified Partners" tool integrations.

Why 58K stars: first broad, free, MIT marketing pack for coding agents at the moment skills went mainstream; one install covers 50 tasks; skills cross-reference each other; it is actively versioned (big changelog, evals per skill); and it pulls in named practitioner playbooks (Dara Denney, Oren John, Profound) so it reads as practitioner knowledge, not generic GPT advice. The strongest unique asset is the anti-AI-slop writing rules (`skills/copywriting/references/ai-tells.md`), which every writing skill inherits.

### Skill triage
Read in full (content-relevant): `social` (+ `short-form-video.md`, `platforms.md`, `post-templates.md`, `reverse-engineering.md`, `platform-limits.md`, `carousel-frameworks.md`), `copywriting` (+ `ai-tells.md`, `copy-frameworks.md` clarity section), `marketing-psychology`, `video` (+ `edit-anatomy.md`), `ad-creative/references/hook-system.md` and `short-form-video-specs.md`, `content-strategy` (first 200 lines), `launch` (philosophy and outline).

Skimmed, unrelated to reels (confirmed from descriptions/headings): ab-testing, ads, ai-seo, analytics, aso, attribution, churn-prevention, cold-email, co-marketing, competitor-profiling, competitors, conversion-tracking, cro, directory-submissions, emails, events, free-tools, lead-magnets, link-building, offers, onboarding, paywalls, popups, pricing, programmatic-seo, prospecting, public-relations, referrals, revops, sales-enablement, schema, seo-audit, signup, site-architecture, sms. Marginal (not read in full): community-marketing, influencer-marketing, image, marketing-ideas, marketing-council, marketing-loops, copy-editing (a line-edit pass over the same ai-tells rules), customer-research, reverse-engineer-marketing.

## 2. Rules relevant to short-form social

### Hooks
- Video hook = three simultaneous parts: visual action, spoken line, on-screen text, all in the first second. (`skills/social/SKILL.md`, "3-Second Rule")
- No-duplication rule: the three parts must complement each other, not repeat the same words. (`skills/ad-creative/references/hook-system.md`)
- Build hooks top-down: segment, then motivation (in the audience's own words), then format, then the line. Spread hooks across segment x motivation cells rather than rewording one. (`hook-system.md`)
- Opening-move menu: curiosity gap (withhold the noun, must pay off), bold falsifiable claim, first-person confession, before/after, hyper-specific POV, the exact question people type into search or ChatGPT, countdown/challenge, proof-first (show the result), choice between two real options, old vs new, us vs them, false assumption, declaration then doubt. (`hook-system.md`)
- Contrast hooks (choice, old/new, us/them) suit educational content; both sides must be real options and the video must pick one. (`hook-system.md`, `social/references/short-form-video.md`)
- Hook libraries by goal: curiosity for engagement ("I found a feature in [product] that saves me [X]", "Am I the only one who didn't know this?"), value for saves ("[Topic] in 60 seconds", "If you're struggling with [problem], watch this"), story for watch time ("I used to think X. Then Y happened."), controversial for comments. (`social/references/short-form-video.md`)
- Text hook formulas: "I was wrong about X", "[Result] in [short time]", "I almost [mistake]", "How to [outcome] (without [pain])", "Stop [mistake]. Do this instead", "I stopped [practice] and [result]". (`social/SKILL.md`, `post-templates.md`)
- Hook slop to avoid: generic "POV:", "Stop scrolling", "Here's what nobody tells you about X". POV only when hyper-specific. (`ad-creative/SKILL.md` ~line 313)
- The on-ramp (about 3-15 s) must extend the hook's premise; pivoting to a pitch kills hold rate. Changing a hook means rewriting the on-ramp too. (`hook-system.md`)
- Decode the first 2 s of a reference in most detail; it carries most retention. (`video/references/edit-anatomy.md`)

### Script structures
- Problem-Solution 15-30 s: hook problem 0-3, agitate 3-10, solution 10-25, CTA 25-30. (`social/SKILL.md`)
- Tutorial 30-60 s: show the end result first (0-3), "here's how" overview (3-8), quick steps, result + CTA. (`social/SKILL.md`)
- List 30-60 s: one item every 5-8 s. (`social/SKILL.md`)
- Story arc 45-60 s: tease outcome, setup and stakes, journey, resolution, lesson. POV/skit 15-30 s: text sets scene, act it out, punchline. (`short-form-video.md`)
- Reel script: hook 0-2, setup 2-5, value 5-25, CTA 25-30. (`post-templates.md`)
- Script template fields per beat: visual, audio, text overlay; CTA has verbal, text, action. (`short-form-video.md`)
- Overview before detail: say "4 steps, 10 minutes" before step 1 so viewers commit. Lead with the finished result. (`social/references/carousel-frameworks.md`, Demo Walkthrough)
- Creator formats relevant here: Reaction + Demo hard cut (~9-12 s, hook caption as inner monologue), "No yapping" split-screen tutorial (input on one half, output on the other, step captions at the seam), greenscreen reaction / commentary (creator cut-out over the screen recording, starts big then shrinks to a corner), Yapper (one person to camera, story with the product as the turn, never a feature list). (`ad-creative/references/short-form-video-specs.md`)
- Founder arcs: hero's journey (problem, backstory, attempt, failure, epiphany, breakthrough, cliffhanger), Math (cheap budget challenge beats luxury), Shiny object, learner or expert niche guide (be honest which you are). (`short-form-video-specs.md`)

### Edit and caption rules
- Captions: max 2 lines, 3-5 words per line, bold sans with black outline, highlight key words, timed to speech. (`social/SKILL.md`)
- Organic-looking captions: white fill, black stroke, no pill, static with no entrance animation; animated captions read as branded. (`short-form-video-specs.md`)
- Safe band on 1080x1920: keep clear 220 top, 500 bottom, 180 each side, giving a 720x1200 text band from y=220 to y=1420. (`short-form-video-specs.md`)
- Organic reels: often post without baked music and add trending sound in-app; fade music over last ~0.8 s if baked. (`short-form-video-specs.md`)
- Vlog cut cadence: 0.5-1 s per shot; record the voice track first, lay clips under it. Shoot close/medium/wide, 2-3 s clips. (`short-form-video-specs.md`)
- Screen recording: zoom in on what matters, cursor highlight, smooth moves, face in the corner boosts engagement. (`short-form-video.md`)
- Voiceover: slightly faster than conversation, vary tone, pause on key points. (`short-form-video.md`)
- Mistakes list: slow hooks, no text overlay, poor audio, too long, no CTA, ignoring comments in the first hour. (`social/SKILL.md`) Over-producing; authentic often beats polished. (`video/SKILL.md`)
- Reverse-engineer an edit into a beat sheet (shot, cut rhythm, on-screen text, caption style, motion, B-roll, sound, hook, pacing curve) plus 3-5 "signature moves". Copy the grammar, never the creative. (`edit-anatomy.md`)

### Writing (applies to captions and spoken lines)
- Bans: "It's not X, it's Y" contrast reveals; "No X, no Y, no Z" lists; trailing comma pile-ons; self-answered questions ("The result?"); colon reveals; stock phrases ("Here's the thing", "Unlock the power of", "game-changer"); em dashes in social posts. (`copywriting/references/ai-tells.md`, `social/SKILL.md`)
- Social tells: broetry (one sentence per line throughout), engagement bait ("Agree?", "Let that sink in"), fake vulnerability, emoji bullets. (`social/SKILL.md`)
- Caps: one fragment and one list of three per post; no stacked staccato bursts; no wisdom-shaped closers or tidy kicker lines; no self-narration ("Here's why this matters"). (`ai-tells.md`)
- Three-question gate per line: can the viewer picture it, can it be proven true or false, could a competitor say it word for word. (`copywriting/SKILL.md`)
- Ration the punch: one or two punchy moments per piece. (`copywriting/SKILL.md`)
- Specific over vague ("47 days", not "a while"); smart friend sharing a discovery ("I found that...", not "You should..."). (`social/references/reverse-engineering.md`)
- Clarity over cleverness; "Now you can..." test for any benefit line. (`copywriting/references/copy-frameworks.md`)
- Human Action Model spine: current discomfort in their words, better vision, path to act. (`copy-frameworks.md`)
- Use the audience's own vocabulary, mined from top niche posts and comments. (`hook-system.md`)

### Psychology (`skills/marketing-psychology/SKILL.md`)
Most useful for reels: curse of knowledge (test with beginners), Zeigarnik open loops, peak-end rule (design one peak and a strong end), pratfall effect (small flaw makes you likable), mere exposure (consistency), liking/similarity and unity (insider language), reciprocity (give value first), loss aversion, contrast effect (show the before), availability (vivid examples), paradox of choice / Hick's law (one CTA), activation energy and BJ Fogg (make the first step trivially easy), survivorship bias when copying viral hits. Pricing and funnel models are irrelevant.

### CTA
- Every video needs one CTA telling viewers what to do. (`social/SKILL.md`)
- One CTA, not three. (`carousel-frameworks.md`, Hick's law in psychology)
- Formula for buttons: action verb + what they get. Avoid "Learn more", "Get started". (`copywriting/SKILL.md`, `ad-creative/SKILL.md`)
- CTA patterns: question, agree/disagree, tag someone, save this; DM trigger "Comment X and I'll send you...". (`reverse-engineering.md`) Note: "Agree?" is also listed as banned bait in `social/SKILL.md`; the repo contradicts itself.

### Pillars, cadence, metrics
- 3-5 pillars; example split 30 insights / 25 behind-scenes / 25 educational / 15 personal / 5 promotional. (`social/SKILL.md`)
- Instagram: Reels get about 2x static reach, first frame must hook, saves and shares beat likes, consistency over perfection. Caption visible before "more" is about 125 chars; 3-5 hashtags, 5 max. (`platforms.md`, `platform-limits.md`)
- Reels 15-30 s optimal per their table; cadence 3/week minimum to maintain, 1/day to grow. (`social/SKILL.md`, `short-form-video.md`) Unsourced numbers.
- Pivot rules: 5+ videos under 1% completion, change hooks; high views low follows, check CTA and audience fit; high saves low shares, valuable but not social. (`short-form-video.md`)
- Diagnose by funnel stage: weak 3 s view rate means fix the visual opening; weak hold means fix seconds 3-15; change one component per test. (`hook-system.md`)
- Fidelity ladder: test hunches cheap and fast, spend production only on angles that showed a signal. (`hook-system.md`)
- Batch: ideate 10-20, script 5-10, film in one block. (`short-form-video.md`)
- Content as product; shareable content leads with a novel insight or counterintuitive take; meta/behind-the-scenes content works. (`content-strategy/SKILL.md`) "Launch again and again": every feature update is a new moment. (`launch/SKILL.md`)

## 3. What carries over to santa.claude

Carries over:
- Three-part hook with no duplication: face/action on screen, spoken line, and a different overlay line. Fits the face-in-frame format directly.
- Proof-first and tutorial-shows-result-first: open on Claude's finished output (the snake game, the artifact), then rewind to how.
- Question hook using the exact phrase people type into Claude/ChatGPT; "Am I the only one who didn't know this?" for hidden features (slash commands reel).
- Choice / old-vs-new contrast hooks for comparisons (vague vs specific prompt is already this shape: reel 3), with the rule that the video must take a side.
- On-ramp rule: seconds 3-15 must continue the hook's promise, not detour into intro.
- Overview before steps ("3 prompts, one game") to hold viewers through a tutorial.
- Greenscreen commentary / split-screen layouts match the existing Peek and Split layouts (DEC-7, DEC-8); the corner-shrink move is a cheap upgrade.
- Caption rules: 2 lines, 3-5 words, keyword highlight, static, inside the 720x1200 safe band (check Remotion layouts against y=220..1420).
- Music added in-app, not baked (already DEC-5; repo agrees).
- Learner POV honesty, pratfall, peak-end: show Claude failing once (e.g. Moth Run bot stuck) as the funny peak, end on the win.
- Ai-tells blacklist for every caption and script line, plus the three-question gate and "smart friend discovery" voice. Kills generic AI-channel tone.
- Funnel diagnosis and one-change-per-reel testing, using Instagram insights (3 s views, average watch time, saves, shares).
- Curse of knowledge: test scripts on someone who has never opened Claude.
- Caption: first 125 chars restate the hook with a specific outcome; 3-5 hashtags; one CTA (e.g. "Comment PROMPT for the prompt" DM trigger).

Does not fit:
- B2B/SaaS conversion machinery (landing pages, pricing psychology, ads funnels, CVR, offers, pricing tiers).
- Content pillar mix with 5% promotional; there is no product to sell yet (app deferred until 10 reels).
- High cadence (1-4/day, 1-2 Instagram posts per day): unrealistic for an edited reel pipeline; repo numbers are unsourced.
- "Reels 15-30 s optimal": tutorial reels here run ~50 s; treat as a nudge to cut, not a rule.
- Paid-ad formats (Authority, VSL, street interview, ASMR) and rights-gated duets.
- Engagement-bait CTAs ("Agree?", "Tag someone"): contradicted inside the repo itself; skip.
- Emotional-vulnerability scripts ("my hands were shaking") from `reverse-engineering.md`: conflicts with the repo's own fake-vulnerability ban and with the fun tone.
- Platform specifics for LinkedIn, X algorithm, Telegram.
