# Reel 3: one giant prompt vs four small prompts

Spoken words: `script.txt` (135 words, about 40 s). Shots, graphics and sounds: `board.json`, poster style.
Preview it before filming: run the `storyboard` workflow with `03-build`, or `python -m editor plan 03-build` and then `play 03-build`.

One idea: the bigger the project, the more a giant prompt forgets. One job per prompt.

## Film
One continuous take of the whole script, chest up, front light, clip-on mic, full phone resolution.
Leave space above your head: headlines sit there on face shots.

| Line | Do |
|---|---|
| Your giant prompt is quietly breaking your project | already leaning in on the first frame |
| You are a world-class senior game developer | posh voice |
| But it quietly forgot the sparks | lean in, lower voice |
| Four tiny prompts | four fingers |
| And the bigger your project gets | slower, straight to the lens |
| Comment SNAKE | point down |
| And I will see you in the next one | same pose as your first face shot |

## Screen recordings still needed
The snake games in the preview are drawn stand-ins. Record these and put them in `broll/`:
1. Round 1: the game from the giant prompt, including what it got wrong.
2. The game after each of the four prompts.

The script states a result: 4 of 5 plus a bug, against 5 of 5. The games in `games/` were cut down by hand to show it. Run both rounds for real before filming and change the script to whatever happens, because the reel presents it as a test.

## The four prompts (the comment freebie)
1. make a snake game in my browser
2. orange and black. make it glow
3. sparks and a little sound when it eats
4. shake when i die. faster as i score

## Round 1 prompt, in full
> You are a world-class senior game developer with 20 years of experience in HTML5 canvas games. Your task is to create a production-quality, highly polished implementation of the classic Snake game that runs in a web browser. Requirements: The game must be rendered on an HTML5 canvas with a responsive layout that scales to any screen size while preserving the aspect ratio. The game loop must use requestAnimationFrame with a fixed timestep accumulator for deterministic updates independent of frame rate. Implement smooth interpolated movement between grid cells rather than discrete jumps. The visual design should follow a modern dark aesthetic using an orange (#D97757) accent on a near-black (#17100B) background, with subtle glow effects, rounded snake segments, and a distinct head with eyes that face the direction of travel. When the snake consumes food, emit a particle burst of at least 20 particles with randomized velocity, lifetime and fade, and play a short synthesized sound using the Web Audio API (no external audio files). On collision with a wall or itself, trigger a screen shake effect lasting 300-500ms with decaying amplitude, play a lower-pitched game-over sound, and display a game-over overlay with the final score, high score and a restart prompt. Difficulty must scale progressively: the tick rate should increase by a fixed percentage every 5 points, capped at a sensible maximum. Persist the high score using localStorage. Input handling must support arrow keys, WASD, and touch swipe gestures with a minimum swipe distance threshold, and must buffer up to two queued direction changes to prevent missed inputs during fast turns, while disallowing 180-degree reversals. Include a start screen, a pause feature on the spacebar and on tapping a pause button on mobile, and ensure the code is clean, well-organized, and free of bugs. Think step by step and ensure every requirement is satisfied.

## Post
- Caption line 1: "Your giant prompt forgets things. Comment SNAKE for the four small ones."
- Cover: GIANT PROMPT, ONE BUG
