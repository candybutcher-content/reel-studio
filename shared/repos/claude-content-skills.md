# Ootto-AI/claude-content-skills

Cloned 2026-11-04 (depth 1) to `research/repos/src/claude-content-skills`. Plugin version 1.4.0, MIT. No code was run.

## Files opened

Every text file was read in full: `README.md`, `LICENSE`, `.gitignore`, `install.sh`, `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`, `skills/hook-mining/mine_hooks.py`, `skills/humanizer/LICENSE`, `skills/agent-reach/references/{career,dev,search,social,video,web}.md`, and all 55 `skills/*/SKILL.md` files:

ab-hook-tester, agent-reach, ai-brain, analytics-readout, audience-personas, b-roll-shot-list, best-time-scheduler, bio-profile-optimizer, campaign-brief, caption-and-hashtags, carousel-builder, collab-outreach, comment-mining, comment-responder, community-engagement-plan, competitor-positioning, competitor-teardown, content-audit, content-calendar, content-factory, content-pillar-builder, content-repurposer, content-research, cover-thumbnail-brief, creator-outreach, cross-platform-distribution, cross-platform-reformatter, cta-writer, dm-script-writer, going-viral, hashtag-keyword-research, hook-mining, humanizer, influencer-partnerships, launch-retrospective, linkedin-thought-leadership, on-screen-text-writer, paid-social-brief, positioning-audit, profile-conversion-audit, reel-analyzer, reel-builder, reel-scripter, series-planner, social-analytics-report, social-listening, social-proof-mining, story-sequencer, trend-spotter, ugc-creator-brief, utm-campaign-plan, viral-carousel, viral-hook-writer, virality, x-thread-strategy.

Binary assets: `assets/workflow.png` was viewed. It is a 4-box diagram (Obsidian, then Claude + MCP, then hooks/scripts, then reels) with no other content. `banner.png` and `star.png` are decorative README images and were not opened.

The repo's own counts don't agree with each other. `plugin.json` says 13 skills, the README says 30 Instagram skills, and the folder holds 55. The last ~20 (campaign-brief, utm, paid-social, linkedin, x-thread and so on) are generic marketing-ops prompts written in a different, compliance-heavy style.

## 1. What it does, and the moat

It is a set of copy-paste Claude prompts ("skills") that run an Instagram reel pipeline: scrape demand, tear down a viral reel, write hooks, script, build or render, caption, post, then turn comments into DM leads. `content-factory` chains them together and is meant to run 3 times a day. Most skills are short prompt templates of 1-3 KB. Three are substantive: `virality` (an empirical hook rulebook), `going-viral` (strategy), and `humanizer` (an AI-prose cleaner vendored from blader/humanizer). `agent-reach` (a scraping router) is vendored from Panniantong/Agent-Reach, and `hook-mining` has a small Python CSV miner.

Why it exists: it is a lead magnet for Ootto, an ops-automation SaaS. Every file ends with a demo CTA, and reel-builder mentions a "$599 done-for-you" tier and a "$20 self-serve" tier.

The moat is `skills/virality/SKILL.md`. It holds first-party, frame-level evidence from a single Claude-tutorial Instagram account (@jayantcreates.ai): side-by-side tables of the first 3 seconds of their 7 biggest winners and 7 worst flops, plus an 8-point hook checklist. The niche is almost the same as santa.claude's (Claude + Instagram tutorials). Generic hook-writer repos don't have this. Everything else is template prompting you could write yourself.

## 2. Rules, by category

### Hook: timing and frame rules
- Viewers decide in the first 3 s. Something extraordinary has to happen on screen in that window. Never a title card, logo fade, or "Hi guys, today..." (`skills/virality/SKILL.md`, Rule 1).
- The 8-point checklist. Every hook must pass all eight, or you rewrite it before writing anything else (`skills/virality/SKILL.md`):
  1. Frame 0 is already moving. No fade-in, black frame or empty frame.
  2. Frame 0 shows something the viewer recognises instantly (the platform logo, the app, their problem), not abstract art.
  3. The biggest element owns at least 40% of the frame and moves from frame 1.
  4. Something extraordinary happens before 3 s: it explodes, burns, breaks, builds itself, or a number races and locks.
  5. The claim lands at about 1.2-1.6 s, word by word, big, high contrast. Never at 0 s and never after 3 s.
  6. The first spoken word comes within 0.5 s, and it is the subject ("Business owners:", "Claude just..."), not filler.
  7. It works on mute.
  8. It is about the viewer's account or business, not about you or AI in general.
- Order is motion, then lock, then claim: let the moving element run about 1 s, lock it, then spring the one-line claim (`skills/going-viral/SKILL.md`, Step 2).
- "Frame 0 IS the hook". No fade from black, no slow logo build, no title card (`going-viral`).
- Front-load the hook so the payoff lands in the first ~1.5 s. The README, content-factory and reel-builder all say the hook carries 80% of the result.
- The hook needs a gripping visual, not just text (`skills/reel-builder/SKILL.md`, non-negotiable 1).

### Hook: winner patterns (`skills/virality/SKILL.md`)
- Two logos the viewer knows on frame 0 (Claude + Instagram), joined by a line, plus sign or cable. Five of their seven biggest reels did this.
- Something moves on frame 0: a counter climbs, a cable connects, a character drops in, a logo breaks, a headline burns.
- The claim builds word by word in sync with the voice, big and high contrast.
- It promises a result on the viewer's own account ("your Instagram", "edit video", "make reels").
- Curiosity or contrarian words: "doesn't make sense", "don't post anything else until", "99% don't know", "just broke Instagram".
- The real product appears fast: the real Claude app, the real connector.
- The winners' frame 0-3 s, in brief:
  - 346K: logo + logo = fire emoji, laptop slides up, words land one at a time.
  - 306K: "How to edit video with Claude" over a scrubbing timeline, then a giant "7" slams in.
  - 277K: logos joined plus a counter climbing from 0, with "Don't post anything else on Instagram until...".
  - 225K: glowing cable between the logos.
  - 132K: skill file wired to Claude, and a hand reaches in.
  - 132K: LIVE badge plus a news headline bar.
  - 101K: Claude character rains down as voxels and burns the headline.

### Hook: banned patterns (losers, all under 1,000 views; `skills/virality/SKILL.md`)
- Abstract backgrounds with no brand the viewer knows (tunnels, space, clouds, gradients).
- A static card, where the frames at 0.5 s and 3 s look the same.
- An empty or black frame 0.
- Small, low-contrast text (thin serif, pale colours).
- Topics about AI or Claude in general, the future, or "me". "Claude took over my Instagram" flopped, and so did "7 Claude tricks that feel illegal to know" (335 views).
- The key example: the same "99% of Claude users don't know this" hook got 522 views on a blank card and 35,834 views when it was typed live inside the real Claude app, then cut to the product. Their takeaway is that the words never made the difference; what happened on screen did.

### Hook: formulas and templates
- Angle spread to generate from (`skills/viral-hook-writer/SKILL.md`): bold claim or contrarian take; "If you [situation], do this"; mistake / "stop doing X"; number + payoff; curiosity gap; result-first ("I went from X to Y"); a question that names the pain. Each hook stays under 12 words and in spoken language, and each gets a 3-5 word on-screen version. Write 10, then mark the 3 to test first.
- Rotation angles (`skills/virality/SKILL.md`, Rule 5):
  - Result first.
  - Self-proving ("Nobody filmed this video. It's me, Claude.").
  - Contrarian ("Stop paying an agency...").
  - Pain first.
  - Something breaks ("Claude just broke Instagram", where the thing on screen literally breaks).
  - Never the same framing twice in a row.
- Curiosity-gap templates (`skills/going-viral/SKILL.md`, Step 3.5):
  - "I did [X] for [N] days, [Day N] broke everything."
  - "The one [setting/prompt/step] nobody talks about, and it's #[N]."
  - "Watch till the end, the last one is the only one that actually worked."
  - "[N] ways to do [X]. #[N] should be illegal."
  - Show the result and withhold the mechanism.
- Open a gap, not a fact: "the one setting that doubled my reach" beats "here are some reach tips" (`going-viral`).
- The "N things nobody uses" listicle wears out fastest, so don't default to it. The meta "this was made by AI" angle is the strongest, but only when it is true (`going-viral`).
- Content-factory's daily rotation: result/proof, then how-to, then contrarian (`skills/content-factory/SKILL.md`).
- Hook-mining remix rule: keep the psychology and swap only the power words. Hold fixed the pattern, clause order, numbers, rhythm and syllable shape, where the tension resolves, and the point of view. Never ship a mined hook verbatim, never change the structure, rank before you mine, and weight by performance rather than count (`skills/hook-mining/SKILL.md`). Example: "You're using Claude wrong" becomes "You're prompting Claude backwards", which is fine; "Many people use Claude incorrectly" fails because the tension is gone.
- `mine_hooks.py` sorts hooks into 12 patterns by regex: result-proof, time-bound, contrarian, secret-gap, listicle, how-to, warning-fear, newsjack, comparison, question, curiosity-tease, plain-statement. It also has a list of about 48 power words (free, secret, nobody, stop, never, insane, illegal, broken, ...).
- Hook-mining failure modes: the curiosity gap resolved inside the hook loses the tension, because the payoff belongs after the hook.

### Hook: testing and scoring
- A/B test two hooks that use different mechanisms, not one hook reworded. Keep the cover, length, caption and posting time the same. Judge on 3 s retention, not likes, and state roughly how many views you need before the result means anything. If both hooks pull the same lever, replace one (`skills/ab-hook-tester/SKILL.md`).
- Generate 10 and test 2-3, because "the hook you love is rarely the one that wins" (`viral-hook-writer`).
- To diagnose a flop, look only at frame 0, 0.5 s, 1 s, 2 s and 3 s. Compare against the loser patterns, check Rules 2-4, then give the one change that mattered most and a rewritten hook (`virality`).
- Retention drop points (`skills/analytics-readout/SKILL.md`): a drop at ~3 s is a hook problem, at ~12 s a middle problem, and at the end a CTA problem.
- The rubric is the 8-point pass/fail checklist above. There is no numeric scoring anywhere else in the repo.

### Retention and structure
- Re-hook at the dips, around 4 s, 9 s and 15 s, with a micro-loop line ("but here's the part nobody tells you...", "wait for the last one") (`going-viral`, Step 3).
- Open loops must stay open past the 7-15 s checkpoint (`going-viral`, intro).
- The incentivised wait works as promise, withhold, escalate, pay off (`going-viral`, Step 3.5):
  - Tease the payoff and where it lands in the hook.
  - Number or date the beats so the viewer always sees the finish line.
  - Each beat outdoes the last, and the best one comes last.
  - The payoff must be real, and the loop is never resolved in the middle.
  - Vague "stay tuned" doesn't work; name the concrete reward.
- Keep it short and rewatchable. The reel teases and the caption delivers. A tight loop drives replays, and replays drive reach (`going-viral`).
- Pick ONE goal before scripting, because the goal sets the emotion and the mechanic (`going-viral`, Step 1):

| Goal | Emotion | Mechanic |
|---|---|---|
| Save | relief + fear of forgetting | a numbered list assembled on one frame, plus "save so you don't lose it" |
| Share | awe / indignation / status | open on the result, then reveal how; "send to someone still doing it the hard way" |
| Follow | FOMO + aspiration | a gap shown visually (manual you vs automated them), a real climbing number, a consistent look |
| Lead | greed + curiosity | show the value, withhold the deliverable, "comment WORD" |

- Optimise for identity signal (sharing has to make the sender look smart or early) and for high arousal (awe, anger, FOMO) over calm tips (`going-viral`).
- Script structure (`skills/reel-scripter/SKILL.md`):
  - Hook 0-3 s.
  - Context 3-8 s.
  - Value 8-30 s (3 fast concrete beats).
  - Payoff + CTA in the last 5 s.
  - Total 30-45 s, about 140 spoken words, read aloud and cut 20%.

### Scripting
- The viewer is the main character and the tool is the vehicle. Bad: "7 Claude tricks that feel illegal to know". Good: "Editing a video? Just tell Claude" (`virality`, Rule 2).
- Model the format, never the words. Copies get buried by Instagram originality systems (README, content-factory, reel-analyzer, competitor-teardown).
- Reel-builder output is a table with one row per beat: spoken line, on-screen text, visual, seconds. Total length matches the reference within ±2 s. Then 3 hook options, the full voiceover as a paragraph, and a caption (`skills/reel-builder/SKILL.md`).
- Virality's reel plan format: describe frame 0 and every 0.5 s up to 3 s, mark the checklist ticks, write each script line next to "on screen: ...", then the CTA keyword and what the DM delivers (`virality`).
- Spoken keyword: say the searchable phrase out loud, because transcripts are indexed (`skills/hashtag-keyword-research/SKILL.md`).
- Humanizer rules for script and caption copy (`skills/humanizer/SKILL.md`). Patterns 1-5 justify an edit on a single sighting:
  - (1) "not X but Y" contrasts.
  - (2) one-line closers like "Let that sink in", rows of fragments, ALL CAPS for emphasis.
  - (3) sayings that only sound deep ("the real question is").
  - (4) staged run-ups: "Let's dive in", "Here's the thing", "The thing is", "Honestly?", "Real talk".
  - (5) arguing with no one ("Don't get me wrong").
  - Also: forced triads; no em or en dashes unless the writer's own sample uses them; stock AI words (delve, crucial, pivotal, robust, showcase, testament, quietly, ...); inflated significance; sales language; bold-label lists; chatbot residue.
  - Vary sentence length. Never add facts.

### Editing, pacing and visuals
- Every line is shown, never just said: the visual changes on every spoken line, and each sentence gets its own on-screen mechanism (a screen that types, a counter that climbs, a phone that receives a message) (`virality`, Rule 3).
- Nothing is static. If two frames a second apart look the same, add motion. Every element keeps a low-amplitude idle motion (`virality`, `going-viral`). A frozen frame is where people scroll.
- Text appears word by word, in sync with the voice (`virality`).
- Show real proof (real screens, real numbers). A fake number gets caught and kills trust (`virality`, `reel-builder`).
- Stock footage: pick the clip where something visibly happens, and search for the action or emotion ("woman jumping with joy"), not the noun. Cut the person out and put the words behind them (`virality`).
- Sync visuals to the voiceover, not the wall clock. Transcribe word timestamps, cut on the word, and lead the cut by about 10 frames (`reel-builder`, non-negotiable 3).
- Character beats are one forward action. Never ping-pong a small set of poses (A, B, A, B), because it reads as replaying (`reel-builder`).
- Emphasis text must be high contrast on every background. Their example is amber `#FFCC33` with a dark outline stroke (`reel-builder`).
- Render engine: Remotion for hook, text, payoff and CTA beats ($0). Seedance on Runway (`seedance2`, 720:1280, about 5 s clips, $6-12 per reel) only for cinematic acting beats (`reel-builder`).
- Before you ship, extract frames at about 12 fps. Check that motion is progressive, that no beat freezes while the voiceover talks, and that each cut lines up with its narration cue. Then watch the whole reel end to end (`reel-builder`).
- On-screen text (`skills/on-screen-text-writer/SKILL.md`):
  - One line per beat, written as the headline of the beat, not a transcript.
  - Mark one emphasis word per line.
  - Tie each line to the spoken word it appears on.
  - Flag lines over ~7 words.
  - Do a mute pass: if the text alone doesn't make sense, rewrite it. Text that duplicates the voiceover word for word "is doing no work".
- B-roll (`skills/b-roll-shot-list/SKILL.md`):
  - Shoot in filming order, grouped by location.
  - Every shot covers a line, and orphan shots get cut.
  - Mark essential vs nice-to-have.
  - Write stock search terms for anything you can't film.
- Cover (`skills/cover-thumbnail-brief/SKILL.md`):
  - 3-5 words, legible at 150 px wide.
  - Keep text clear of the top ~12% and bottom ~20% (platform UI).
  - Family resemblance to the last 8 covers, with enough contrast not to disappear.
  - "Legibility beats cleverness."

### Captions, hashtags and search
- The first caption line is the only one shown before "more", so treat it as a second hook. Then 2-4 short lines of value and one CTA (`skills/caption-and-hashtags/SKILL.md`).
- Virality's caption order: problem, solution, the steps, then the keyword (`virality`).
- Put the comment keyword in the first line of the caption (`going-viral`, `virality` Rule 4).
- Hashtags (`caption-and-hashtags`): 12-15, tiered (broad 1M+, mid 100k-1M, niche under 100k), placed in the first comment, not the caption, together with a question that sparks replies.
- hashtag-keyword-research gives a different split: 2-3 broad, 5-7 mid, 5-8 niche. It also says the caption keyword phrase matters more than tags, because captions are indexed. Keep a core set and a rotating set, and don't pad to 30.
- Add alt text (`caption-and-hashtags`).

### CTA
- One action only: save, share, follow, or comment a keyword (`going-viral`, `cta-writer`).
- The reason line before the ask "does more work than the ask" (`skills/cta-writer/SKILL.md`).
- The keyword should be easy to spell, hard to autocorrect, and not used recently (`cta-writer`).
- End with "Comment SETUP and I'll send you the setup". The DM must really deliver (`virality`, Rule 4).
- Close on an on-screen CTA card, ideally an IG-composer graphic that types the keyword. Use the same keyword as the caption and the auto-responder (`reel-builder`, non-negotiable 5).
- Links go only in the DM, never in a public comment, which gets reach-suppressed. If a comment matches no rule, defer it to a human (`skills/comment-responder/SKILL.md`).
- DM flow (`skills/dm-script-writer/SKILL.md`):
  - Message 1 delivers with no pitch and ends with one qualifying question.
  - Each message stays under 950 characters.
  - On Instagram a private reply to a comment works once; after that the user must message back first.
- Honesty rule throughout: tease, never lie. Every loop and every promised DM must close.

### Format and series (for reference)
- Series: a sayable name, the same opening device and beats, 12 episode premises, and a stated reason why missing one would bother someone. "Weekly means weekly" (`skills/series-planner/SKILL.md`).
- Pillars: 3-5 at most; "six pillars is no pillars" (`skills/content-pillar-builder/SKILL.md`).
- Bio: the name field is indexed by search. Line 1 says who it's for and what they get, line 2 is proof, line 3 is the ask. Pin proof, then offer, then best teach (`skills/bio-profile-optimizer/SKILL.md`).
- Outliers: about 2-3× the account median counts as a spike (`content-research`), and 3× or more counts as viral for carousels (`viral-carousel`). Judge against your own median (`content-audit`, `analytics-readout`).
- Cross-platform: Shorts viewers come from search and want the answer stated up front; TikTok wants tension first; strip foreign watermarks (`skills/cross-platform-reformatter/SKILL.md`).

## 3. Data claims and where they come from

| Claim | Source | Notes |
|---|---|---|
| 262 posts, 3,503,488 views, 124,163 comments on @jayantcreates.ai | `virality` | First party, the author's own account. No raw data is shipped. |
| Jun-Aug: 132 posts, 3 over 10K. Sep-Oct: 130 posts, 31 over 10K, 9 over 100K | `virality` | Before/after on the same account, credited to "everything in this file". There's no control: algorithm, follower growth, and topics like connectors launching could all be confounders. |
| 7 winners (101K-346K) vs 7 flops (279-522) | `virality` | Hand-picked extremes; you can't tell the base rate from this. |
| Curiosity/contrarian words: median 6,950 vs 4,352 views | `virality` | Sep-Oct posts only; group sizes not given. |
| "You/your" in first line: median 5,186 vs 3,930 | `virality` | Same window; correlational. |
| Comment keyword in first line: median 5,684 vs 4,311 | `virality` | Same window; correlational (keyword reels may also be push-promoted). |
| Same hook: 522 vs 35,834 depending on the visual | `virality` | n=1 pair, but the cleanest evidence in the repo. |
| "160+ analysed viral reels" | `going-viral` | No list, no method. |
| Berger & Milkman: sharing is driven by high arousal | `going-viral` | Real published research (2012 NYT-article virality study). |
| ~68% share to signal identity | `going-viral` | Uncited. Probably the 2011 NYT "Psychology of Sharing" survey. |
| 70-85% watch sound-off; "80% watching on mute" | `going-viral`, `on-screen-text-writer` | Uncited industry folklore. The two numbers also differ. |
| Keyword CTA converts ~5-15% vs ~1-3% for link in bio | `going-viral` | Uncited. |
| 36,369 views, 20,548 reached in 7 days at 3 reels/day | README, links to an ootto.ai blog | That works out to about 21 reels and roughly 1,700 views each, which is modest. |
| 560 comments classified / 78 posts; 31.1% scroll depth across 727 sessions | README | Not about reel performance. |
| Seedance $6-12 per reel; tiers at $599 and $20 | `reel-builder` | Ootto pricing. |

## 4. Fit for santa.claude (face in frame, teaching Claude, fun)

### Directly usable
- **The 8-point checklist as a pre-render gate for every reel.** The niche matches, and the evidence is from a Claude-on-Instagram account. Points 1, 3, 4, 5, 6 and 7 can be checked in Remotion by frame number. At 30 fps: claim in at frames 36-48, first spoken word by frame 15, motion from frame 0.
- **Show the real Claude app on screen early.** The 522 vs 35,834 pair is the strongest single finding here. For tutorials, open on a live Claude UI that is already typing or producing output, not on a card. This also backs DEC-10's "animated terminal cards". They must move and read as real Claude, not as abstract decoration.
- **The viewer as main character.** Frame hooks as "your ..." outcomes ("Your Claude forgets everything? Type /clear"), not "Claude feature X" or "me".
- **Recognisable-logo frame 0.** Claude mark + a familiar app (Instagram, VS Code, Excel), joined by an animated line or cable. DEC-4 only rules out a Claude logo on the profile picture, so this is allowed in-reel. Check it against the brand rules in DEC-3.
- **Word-by-word captions synced to voice, one emphasis word per line, the mute pass, max ~7 words per line.** These fit the existing whisper-timestamp pipeline (`timeline.json`). Lead cuts by about 10 frames.
- **Idle motion everywhere**, and the rule that frames 1 s apart must differ. Frame-sample the render at about 12 fps to find frozen stretches. That catches problems like the vague.mp4 freeze.
- **Re-hooks at about 4, 9 and 15 s, plus the numbered "escalating series" structure.** This fits reel 3 directly (the three-prompt snake test: prompt 1, 2, 3, with the best/worst result held back for last). Tease the payoff in the hook and never reveal it mid-reel.
- **Rotate angles.** Result first, self-proving ("Claude made this game in 3 prompts"), contrarian, pain first, something breaks. "Something breaks" fits the snake-game bot dying.
- **Cover rules.** 3-5 words, legible at 150 px, clear of the top 12% and bottom 20%, and a family look across the grid. This supports DEC-9.
- **Caption.** Keyword-rich first line, since captions and spoken words are indexed for search. Say the search phrase aloud ("how to use Claude Code").
- **Humanizer patterns for script lint.** Especially the staged openers. Flag: DEC-1 opened reel 1 with "The thing is, a lot of people around me use Claude", and humanizer names "The thing is" as a staged run-up. Virality checklist point 6 wants the subject as the first spoken word, not filler. Worth avoiding in future hooks.
- **A/B discipline.** One variable, judged on 3 s retention. Analytics-readout's drop-point map (3 s hook / 12 s middle / end CTA) applies to Instagram retention graphs.

### Does not fit, or needs adapting
- **Every winner they cite is faceless motion graphics.** There is no evidence in the repo about face-in-frame. Their "static card" failure maps onto a talking head standing still in front of a still background. The fix is to keep frame 0 moving with a UI element owning about 40% of the frame (the Peek/Split layouts, DEC-7/8) and the face as secondary, or to start mid-gesture. This is untested; treat it as a hypothesis.
- **The lead-gen funnel** (comment keyword, auto-DM, DM scripts, Composio auto-posting, 3 reels a day, "$599 tier"). The channel is not selling anything. A comment keyword could still work as a follow/engagement driver, and the virality median data hints it correlates with reach, but only if something real gets sent. Skip the automation stack.
- **"Never about AI in general."** This conflicts on the surface, since the channel is about Claude. The workable reading: make each reel about the viewer's task, with Claude as the vehicle.
- **High-arousal framing** ("you're being ripped off", "should be illegal", "just broke Instagram"). Use it sparingly. It pulls against "fun, not overly educational" less than it pulls against trust; tease, never lie.
- **Seedance/Runway acting beats, Obsidian ai-brain, agent-reach (mostly Chinese-platform scraping), and the marketing-ops skills** (UTM, paid social, LinkedIn, X threads, influencer, campaign brief, retrospective). Not relevant here. This project already has its own memory system.
- **The 30-45 s / ~140-word script template.** Roughly fits. Reel 1 measured 206 wpm, so 140 words is about 41 s at that pace; reel 2 was 53.65 s. Treat 45 s as a soft ceiling.
- **Hook-mining.** Needs a CSV of real hook performance, which this project doesn't have yet. The 37-reel likes sample in memory is too small. Revisit after about 20 posts.
- **Statistical caution.** The medians are correlational, the group sizes are missing, and the before/after has no control. Use them as priors, not as laws.
