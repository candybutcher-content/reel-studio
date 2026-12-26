# Reel 3 brief and storyboard v2 (for script editing)

You are helping edit the script for one Instagram reel. Keep the shot structure unless a change clearly improves the reel, and say why.

## The channel
- Instagram channel teaching people to use Claude, one short reel at a time. The creator (a student) is on camera every reel. Fun and casual, not a lecture.
- Audience: beginners, mostly Indian students who have used ChatGPT or Claude chat but never built anything.
- Look: clay `#D97757`, near-black `#17100B`, Tanker and Satoshi.
- Every reel ends on the sign-off "And I will see you in the next one."

## The idea
**One giant prompt vs four small prompts.** Same snake game, built twice with the same Claude, scored against the same five-item wishlist: orange + black, sparks, sounds, shake on death, speeds up.
- Round 1: one 300-word "expert" prompt. The game looks great, but it forgot the sparks and the snake passes through itself. Score 4/5 plus a bug.
- Round 2: four tiny prompts, one job each. The game builds up step by step. Score 5/5.
- Lesson: the bigger the project, the more a giant prompt forgets. One job per prompt.

The creator's own experience on bigger projects is the source of the claim. The gameplay is staged to show it: the round 1 build has sparks and self-collision removed, the round 2 steps are cut down from one real build, and sparks are drawn bigger to read on a phone.

## Layout
- **FULL:** the creator fills the screen with a big headline behind them.
- **SPLIT:** animated card on top, creator cutout below, clay background, a 2-4 word caption on the card's bottom edge with one word highlighted.
- Progress device: the wishlist chips at the bottom of every game card tick on as features arrive; the round 2 cards count prompt 1/4 to 4/4.
- Length: about 43 s. The creator speaks about 206 words per minute; keep the script around 130-145 words.

## Shot list
| # | Time | Layout | Screen | Caption | Say |
|---|---|---|---|---|---|
| 1 | 0:00-0:03 | SPLIT | both games running side by side, "1 PROMPT" / "4 PROMPTS" | one **giant** prompt | Your giant prompt is quietly breaking your project. |
| 2 | 0:03-0:06 | SPLIT | the five-item wishlist pops in | same **five** wishes | Same snake game, built twice. Same Claude, same five wishes. |
| 3 | 0:06-0:10 | SPLIT | the essay scrolls, counter climbs to 300 | a whole **essay** | Round one. One giant prompt. "You are a world-class senior game developer…" Three hundred words. (posh voice) |
| 4 | 0:10-0:12 | SPLIT | round 1 gameplay | looks **great** | And at first? Looks great. |
| 5 | 0:12-0:17 | SPLIT | eats with no sparks (chip turns ✗), zoom on the snake crossing itself, circle, freeze, meme sting | through **itself** | But it quietly forgot the sparks. And look… the snake goes straight through itself. |
| 6 | 0:17-0:19 | FULL | **4 TINY PROMPTS** | one **job** each | Round two. Four tiny prompts. One job each. |
| 7 | 0:19-0:22 | SPLIT | `make a snake game in my browser`, plain green snake | boring but **works** | One. Make a snake game. Boring, but it works. |
| 8 | 0:22-0:24 | SPLIT | `orange and black. make it glow`, same snake turns orange | orange and **black** | Two. Orange and black. |
| 9 | 0:24-0:26 | SPLIT | `sparks and a little sound when it eats`, punch in on a bite | sparks when it **eats** | Three. Sparks when it eats. |
| 10 | 0:26-0:29 | SPLIT | `shake when i die. faster as i score`, speeds up, crashes, card shakes | shakes when I **die** | Four. Shake when I die. |
| 11 | 0:29-0:34 | SPLIT | scoreboard: 4/5 + 1 bug vs 5/5, 0 bugs | five out of **five** | Same Claude. Giant prompt: four out of five, plus a bug. Small prompts: five out of five. |
| 12 | 0:34-0:38 | FULL | **ONE JOB PER PROMPT** | the more it **forgets** | And the bigger your project gets, the more a giant prompt forgets. One job per prompt. |
| 13 | 0:38-0:43 | FULL | comment bubble "SNAKE", sign-off in clay | comment **SNAKE** | Comment SNAKE and I'll send you all four prompts. And I will see you in the next one. |

## Round 1 prompt, in full
> You are a world-class senior game developer with 20 years of experience in HTML5 canvas games. Your task is to create a production-quality, highly polished implementation of the classic Snake game that runs in a web browser. Requirements: The game must be rendered on an HTML5 canvas with a responsive layout that scales to any screen size while preserving the aspect ratio. The game loop must use requestAnimationFrame with a fixed timestep accumulator for deterministic updates independent of frame rate. Implement smooth interpolated movement between grid cells rather than discrete jumps. The visual design should follow a modern dark aesthetic using an orange (#D97757) accent on a near-black (#17100B) background, with subtle glow effects, rounded snake segments, and a distinct head with eyes that face the direction of travel. When the snake consumes food, emit a particle burst of at least 20 particles with randomized velocity, lifetime and fade, and play a short synthesized sound using the Web Audio API (no external audio files). On collision with a wall or itself, trigger a screen shake effect lasting 300-500ms with decaying amplitude, play a lower-pitched game-over sound, and display a game-over overlay with the final score, high score and a restart prompt. Difficulty must scale progressively: the tick rate should increase by a fixed percentage every 5 points, capped at a sensible maximum. Persist the high score using localStorage. Input handling must support arrow keys, WASD, and touch swipe gestures with a minimum swipe distance threshold, and must buffer up to two queued direction changes to prevent missed inputs during fast turns, while disallowing 180-degree reversals. Include a start screen, a pause feature on the spacebar and on tapping a pause button on mobile, and ensure the code is clean, well-organized, and free of bugs. Think step by step and ensure every requirement is satisfied.

## What I want from you
1. The revised shot list in the same table format, every shot.
2. The revised script in one block, with its word count.
3. A short list of what you changed and why.

Constraints: about 145 words at most; one idea (one job per prompt beats one giant prompt); keep the joke beat; captions 2-4 words with one highlighted word; casual speech for a young Indian creator, not ad copy; first spoken word is the subject; no "hey guys", "the thing is", "let's dive in"; keep the CTA and the sign-off.

Visual version: https://claude.ai/artifact/2GQLS8tMwE9XoLrYMc9Wfq
