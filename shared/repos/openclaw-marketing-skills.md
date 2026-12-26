# openclaw-marketing-skills (LeoYeAI, ~1053 stars)

Cloned 2026-11-04 to `research/repos/src/openclaw-marketing-skills` (depth 1). Read as data only; no code run.

## 1. What it is, and the moat

A pack of 37 Markdown agent skills (`skills/<name>/SKILL.md` + `references/`) for the OpenClaw agent: CRO, copywriting, copy-editing, cold email, email sequences, social content, SEO, paid ads, ad creative, pricing, launch, psychology, plus four "data connector" skills (Google Ads, Search Console, Meta Ads, X via the TweetClaw plugin). A `product-marketing-context` skill writes one `.agents/product-marketing-context.md` that every other skill reads first.

It is an adaptation, not original work. `SKILL.md` (root) says "Adapted from marketingskills by Corey Haines" (links `PlatoTheOne/marketingskills`, i.e. the coreyhaines31/marketingskills lineage). The skill bodies read as that repo's text nearly verbatim (same "Seven Sweeps", same hook lists). What it adds: OpenClaw/ClawHub packaging (`clawhub.yaml`), the four connector skills, TweetClaw promotion, five README translations, and a sponsor banner for MyClaw.ai hosting. The moat is distribution (ClawHub install, translated READMEs, hosted upsell), not content. README positions itself against "Toprank" on connectors.

Video coverage is thin: one Reel script template, a few TikTok bullets, and a generative-video tool list. Most of the repo is B2B SaaS web conversion.

Skimmed and judged unrelated: ab-test-setup, analytics-tracking, churn-prevention, cold-email, competitor-alternatives, email-sequence, form-cro, free-tool-strategy, the four *-connect skills, lead-magnets, onboarding-cro, page-cro, paywall-upgrade-cro, popup-cro, pricing-strategy, programmatic-seo, referral-program, revops, sales-enablement, schema-markup, site-architecture, seo-audit (except its AI-writing reference), ai-seo.

## 2. Rules relevant to short-form video and captions

### Hooks
- The first line or frame decides whether anyone continues. `skills/social-content/SKILL.md` (Hook Formulas)
- Reels: the first frame must hook. TikTok: hook within 1-2 s; first 2 s decide the watch. `skills/social-content/references/platforms.md`; `skills/ad-creative/references/platform-specs.md`
- Five hook families with fill-in templates. `skills/social-content/references/post-templates.md`:
  - Curiosity: "I was wrong about [belief]", "The real reason [X] isn't what you think", "[Result] in [surprisingly short time]", "Nobody talks about [insider thing]".
  - Story: "Last week, [unexpected thing] happened", "I almost [mistake]", "3 years ago I [then]. Today [now]".
  - Value: "How to [outcome] (without [pain])", "[N] things that [outcome]", "Stop [mistake]. Do this instead".
  - Contrarian: "Unpopular opinion: ...", "[Common advice] is wrong", "I stopped [practice] and [result]", "Everyone says X. The truth is Y".
  - Social proof: "[N] people asked me about [topic]. Here's my answer".
- Paid-ad hook types add Specificity ("The exact template we use for...") and Question hooks; the hook/angle is listed as the biggest performance lever. `skills/paid-ads/references/ad-copy-templates.md`
- Why hooks work, as codified: curiosity gap + contrarian; specificity + loss aversion; pattern interrupt invites debate. `skills/social-content/references/reverse-engineering.md`

### Reel structure
- Reel script template: Hook 0-2 s (pattern interrupt or bold claim), Setup 2-5 s (context), Value 5-25 s (the tip), CTA 25-30 s (follow, comment, share, link). `skills/social-content/references/post-templates.md`
- TikTok: start under 30 s; vertical 9:16 only; native and unpolished beats overproduced; educational content in an entertaining wrapper works; reply to comments with videos. `skills/social-content/references/platforms.md`
- Text overlay is essential because most watch with sound off. `skills/ad-creative/references/platform-specs.md`
- Peak-End Rule: viewers judge by the best moment and the ending, so design a peak and a strong close. Zeigarnik: open loops and cliffhangers pull people forward. `skills/marketing-psychology/SKILL.md`

### Voice and script writing
- "Smart friend who figured something out": share discoveries, not lectures; "I found that..." not "You should...". `skills/social-content/references/reverse-engineering.md`
- Specific beats vague: exact numbers and durations ("47 days", not "a while"). Same file; also `skills/copywriting/SKILL.md` and Sweep 5 in `skills/copy-editing/SKILL.md` (round numbers feel made up).
- "Short. Breathe. Land.": one idea per sentence, rhythm of short, short, longer. `skills/social-content/references/reverse-engineering.md`
- Lead with the feeling, then the action ("I was terrified to..."); show vulnerability when real. Same file.
- Clarity over cleverness; customer words over company words; humour only if it does not hurt clarity; rhetorical questions engage. `skills/copywriting/SKILL.md`
- "So what?" test on every claim: each feature needs a "which means..." benefit. `skills/copy-editing/SKILL.md` (Sweep 3)
- Cut intensifiers and filler (very, really, just, actually, basically); swap utilize/leverage for use; sentences usually under 25 words; read aloud to catch tone shifts. `skills/copy-editing/SKILL.md`
- Curse of Knowledge: experts cannot see what newcomers miss; test with someone outside the field. Pratfall Effect: a small admitted flaw makes a competent person more likable. `skills/marketing-psychology/SKILL.md`
- Honest over sensational: no fabricated stats or testimonials. `skills/copywriting/SKILL.md`
- AI-writing tells to avoid in captions: em dashes (called "the primary AI tell"), stock verbs/adjectives/transitions. `skills/seo-audit/references/ai-writing-detection.md`

### Captions and CTAs
- Caption expands the topic, adds context, carries the CTA. `skills/social-content/references/post-templates.md` (Carousel)
- Front-load the hook in the first ~125 characters of Meta primary text; on Reels/Stories overlays keep primary text under 72 chars. `skills/ad-creative/references/platform-specs.md`, `skills/ad-creative/SKILL.md`
- CTA patterns: question ("What would you add?"), agree/disagree, "Tag someone who needs this", "Save this for later". DM trigger: "Comment X and I'll send you...". `skills/social-content/references/reverse-engineering.md`
- No exclamation points; one clear CTA beats three (Hick's Law). `skills/copywriting/SKILL.md`, `skills/marketing-psychology/SKILL.md`

### Platform and algorithm claims (unsourced in the repo)
- Instagram: Reels get about 2x the reach of static posts; saves and shares outrank likes; consistency over perfection; best times 11am-1pm and 7-9pm. `skills/social-content/references/platforms.md`
- Comments are worth more than likes. `skills/social-content/SKILL.md`
- Reach declining: avoid external links in the post body, post more, engage in comments, test video. Same file.

### Process
- Content pillars: 3-5 pillars with a mix percentage (example: 25% educational, 25% behind-the-scenes, 15% personal, 5% promo). `skills/social-content/SKILL.md`
- Reverse-engineer the niche: 10-20 high-engagement creators, 500+ posts, rank by engagement rate, look at the top 10%, codify the top 10 hooks, 5 formats and 5 CTAs, then add your own voice. `skills/social-content/references/reverse-engineering.md`
- Weekly review: top 3 and bottom 3 posts and why. `skills/social-content/SKILL.md`
- Iterate creative: analyse winners and losers, double down on winning angles, test 1-2 new angles, keep an iteration log. `skills/ad-creative/SKILL.md`
- Remotion is recommended for templated vertical video at scale. `skills/ad-creative/references/generative-tools.md`
- Survivorship bias: the viral hit you copy had failures you never saw. `skills/marketing-psychology/SKILL.md`

## 3. Fit for a Claude-tutorial reel channel (santa.claude)

Carries over:
- The Reel timing skeleton (hook by 2 s, value, CTA near the end) and "first frame must hook". A cold open on the face plus an on-screen text hook fits.
- Hook families map well: Contrarian ("Stop pasting your whole codebase into Claude"), Curiosity ("Nobody uses this Claude feature"), Value ("3 prompts that..."), Story ("I almost shipped..."). The reel 1 opener (DEC-1) is already a story/social-proof hook.
- "Smart friend who figured something out" matches the face-in-frame, fun-not-dry goal better than any lecture format. Lead with a feeling or a failure (Pratfall), then the fix.
- Specificity: exact prompts, exact seconds, exact scores (for example, the reel 3 snake test with three prompts) beat "Claude is great".
- Burned-in text overlays for sound-off viewers (already done in Remotion).
- Peak-end: put a visible payoff (the working game, the before/after output) at the end, not only the middle.
- Caption: first line repeats or sharpens the hook; one CTA, ideally a comment/save prompt ("Comment PROMPT for the exact text"), since saves, shares and comments are said to outweigh likes.
- No em dashes or stock AI phrasing in captions; on a Claude channel, AI-sounding copy is especially costly.
- Curse of Knowledge: test scripts on a non-user; explain terms like context window in plain words.
- Reverse-engineer and weekly top/bottom review: the 37-reel and 12-post Instagram samples in memory already start this; formalise top-10% hooks.

Does not fit:
- B2B posting cadence (1-2 feed posts plus 3-10 Stories a day), LinkedIn/X templates, link-in-comments tactics.
- CRO, pricing psychology, scarcity and urgency, discount framing, funnels and paid-ad specs; there is nothing to sell yet (the app is deferred).
- Generative video tools (Veo, Sora and others): the channel is face-in-frame, so AI-generated talent conflicts with its authenticity.
- Platform numbers ("2x reach", posting times) have no source in the repo; treat them as folklore and check against the channel's own Insights.
- "Write from emotion" and "terrified, hands shaking" style melodrama can tip into cringe for a fun tutorial channel; use it lightly.
