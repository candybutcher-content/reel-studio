# Reels 1 and 2 scored against reels/reel_rules.md (2026-11-04)

Method: both finals transcribed with word timestamps (faster-whisper small) and read as frame sheets (first 3 s at 6 fps, then 1 fps). Each category is scored 0-10 against its rulebook section, then weighted. Sound is judged from the code (`Reel.tsx`, `Reel2.tsx` both use `engine/public/sfx/`), not by listening.

Weights: hook 25%, script and retention 20%, show the real thing / proof 10%, pace and layout 15%, captions and text 10%, sound 5%, CTA and ending 10%, filming 5%.

| Category | Reel 1 (31.4 s, intro) | Reel 2 (53.7 s, Claude vs Code vs Duet) |
|---|---|---|
| Hook (0-3 s) | 4 | 7 |
| Script and retention | 4 | 6.5 |
| Show the real thing / proof | 2 | 7 |
| Pace and layout | 7 | 8 |
| Captions and text | 7 | 6.5 |
| Sound | 6 | 6 |
| CTA and ending | 6 | 5 |
| Filming | 5 | 7 |
| **Weighted total** | **4.9 / 10** | **6.8 / 10** |

## Reel 1
Worked:
- Text on screen from frame 0 ("A LOT OF PEOPLE"), word-synced captions with clay highlight, gesturing from frame 0.
- Fast visual changes: the background flips between near-black and clay, big kinetic words ("HI GUYS", "OBSESSED", "LARPING"), roughly every 1-2 s.
- The topic roadmap (tokens, context windows, MCPs ... agentic AI) builds as a map, which works as a series progress device.
- Humour: "larping your way through internships", the "TOTALLY LEGIT" tag. Matches the self-aware-tag rule.
- Ends on the sign-off with an animated Follow pill.

Broke the rules:
- First words "The thing is" are a banned run-up (1.8). The subject ("people who use Claude") arrives at 0.8 s and the claim finishes at 4.2 s, past the 3 s mark.
- "Hi guys, I am a fourth year student..." at 4.4 s, then "So here's the thing" at 10.3 s: a self-intro and a second run-up inside the first 11 s.
- Nothing real is shown: no Claude UI, no output, no proof (rule 0.2).
- No stakes, no open question other than "follow the series", no best-last payoff.
- First cut / new look at 4.4 s (rule: by 2.5 s).
- The CTA is soft ("do consider dropping in a follow").
- Raw footage was 478x850, which caps sharpness.
Fair note: it's a channel intro, and an intro can't follow every teaching rule. The hook and the self-intro could still have been tighter.

## Reel 2
Worked:
- First word is the subject at 0.00 s ("Claude, Claude Code, Claude Duet"). The title stacks word by word in sync, with finger counting from frame 0. The topic is clear by 2 s.
- Comparison framing plus "what's the difference?" sets up a clear open question.
- "1 of 3 / 2 of 3 / 3 of 3" counters on every card: the progress device.
- Re-hooks between the beats: "But what if you actually want to build something?", "What if you want something that works in the background?" (but / therefore style).
- Animated Claude-like UIs (claude.ai chat, a terminal typing the install, VS Code with tests passing, the Duet 7 AM summary with Approve, then Sent). They move on every line and read as the real product.
- Peek layout keeps the face in frame the whole time; a card or caption changes about every 1-1.5 s.
- Sign-off slogan and the Follow pill flip at the end.

Broke the rules:
- No visual hook on frame 0: a static face on a flat clay background (rule 1.6). The first real UI appears at 5.9 s.
- The hook is about the products, not the viewer's task (1.4). "Which one should you use for X?" would put the viewer in it.
- The karaoke highlight lands on filler words ("of", "an", "and", "as"). The rule is one payoff word per line (section 5).
- The OpenAI segment (41.8-47.6 s) is a second idea in a one-idea reel, and it sits where the payoff should be.
- The ending "Stop thinking of AI as just a chatbot. It's so much more" is generic and leans on the "not just X" pattern. There's no best-last reveal.
- The CTA "Follow for more content" is generic: no series hook, no comment keyword, no freebie.
- 53.7 s is long for a three-item explainer. Cutting the OpenAI part brings it to about 46 s.

## What reel 3 should fix first
1. Make frame 0 move with the real thing: the snake game already running, or the terminal typing, with the face beside it.
2. First spoken word is the subject, with no run-up. Hook text lands by about 1.5 s.
3. Put the clay highlight on one payoff word per line, not karaoke on every word.
4. Hold the best result (the prompt that works) for last, and keep one idea throughout.
5. End with a CTA that's tied to the reel: "Comment SNAKE for the three prompts", then "And I will see you in the next one."
