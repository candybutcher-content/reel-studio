# AI-generated reel workflows

Reels made without filming. Each workflow found gets one section here before anything is built. Build one, post it, measure it, then decide on the next.

For each workflow, note:
- **Source:** link and what the creator claims.
- **Steps:** what makes the script, pictures, motion, voice, captions and music.
- **Needs:** tools and accounts, cost per reel, what `editor/` and `engine/` already cover.
- **Risks:** platform rules, AI labelling, rights to voices, music and characters.
- **Verdict:** try, skip or later, and why.

## A. Animated short film with a twist
The user picked this style on 2026-12-27, from two reels.

- **Source:**
  - instagram.com/reel/DhasEYavknV (@lal.creative, 66 s, square, 768,593 likes one day after posting). A pizza courier finds his girlfriend with another man, builds the restaurant they had planned, and later repeats her line back to her.
  - instagram.com/reel/DhZmvJpNDeM (@di44k, 45 s, vertical, 951,572 likes one day after posting). Two old cartoon enemies; the cat has been removing the traps in secret. Made in Melius, whose creator programme the account lists in its bio.
- **Is it luck?** Views seen on the profiles on 2026-12-27. @lal.creative, all 6 reels: 15.4M, 5.2M, 2.6M, 855K, 122K, 50K, with 13.2K followers. @di44k, newest 8 of 29: 15.4M, 559K, 344K, 256K, 113K, 27K, 20K, 15K, with 19K followers. The format can reach millions from a small account, the spread is huge, and few viewers follow.
- **What makes it work:**
  - Starts inside the scene, with no title and no narrator. The conflict is visible in 3-5 s.
  - About 10 spoken lines, each under 8 words. Pictures carry the rest.
  - One object holds the story: a key, a trap, a red bow.
  - A line or act from the start returns at the end with the opposite meaning ("just the delivery boy", then "just a customer"). Write this pair first.
  - One look, one colour per character, the same clothes in every shot.
  - Pace differs: about 25 cuts in 66 s in the first, 9 in 45 s in the second. Slow works when the emotion does.
  - Captions: one short line, white, in the lower part of the picture.
- **Steps:**
  0. Keep one short file per stage (story, shots, assets, prompts, takes) and approve each before the next. @tudormorari.ai splits this over 8 Claude agents (instagram.com/p/DhIMKCAiGQZ); one chat with the same files does the job.
  1. Script: the pair of lines, then 10-20 shots with who, where, action and line.
  2. A character sheet per person, then one still per shot, all in one ChatGPT chat so faces stay the same. `tools/gen_frames.py` does this for YouTube.
  3. For a difficult camera move, block the shot with plain grey shapes first, and give that to the video model as a guide. It costs no credits. Same source; he uses Blender and Seedance.
  4. Image-to-video per shot, 3-8 s, with speech made by the video model.
  5. Cut, captions, sound effects and loudness in our engine, rendered on Actions. Music is added in Instagram.
- **Needs:** steps 1, 2 and 5 are mostly there; the engine has no composition for a row of clips yet. Step 4 is new and costs money. Prices found on 2026-12-27 on reseller pages, not on the official ones: Veo 3.1 Fast about $0.10 per second at 720p with sound, Kling 3.0 about $0.126. So 45-66 s is about $5-8 if every shot works the first time, and about $14-25 at three tries per shot. The number of tries is a guess.
- **Risks:**
  - Original characters only. The second reel uses Tom and Jerry, which belong to Warner Bros. Disney, Universal and Warner have sued AI companies over such output. Copy the idea, old rivals who turn out to be friends, and not the characters.
  - Do not remake the pizza story or its people. Take the structure.
  - Instagram stops recommending realistic AI video without a label. Its help page exempts clearly cartoon-styled video. Label it anyway.
  - Faces drifting between shots is the likely failure.
- **Verdict:** try second, as one 30-45 s test with 2 characters and 8-10 shots, before paying for any subscription.

## B. Faceless motion-graphic explainer
The user wants this as a separate automation (2026-12-27).

- **Source:** instagram.com/reel/Dg-T_nhon82 (@addictive.storytelling, 128 s, vertical, 2,956 likes 12 days after posting). Explains a four-step way to write a story, then gives a prompt to copy.
- **Is it luck?** Eight other reels of the account seen on 2026-12-27: 761 to 16.5K views, median about 1.5K, 1,374 followers. Good craft, small reach so far.
  - The format itself can reach far more. @speedy_devv makes faceless explainers about how everyday tech works. Eight reels seen on its profile on 2026-12-27: 18.5M, 10.9M, 6.4M, 175K, 161K, 45.5K, 23.4K, 12.8K. The top row may be pinned, so this is not an average. The hits explain an object everyone owns (a phone keyboard, a chip). The account belongs to people who sell the Keyframes pack (instagram.com/reel/DhGrNj4OW_3), a paid folder of instructions for Claude Code.
- **What makes it work:**
  - One flat cream background, black shapes, one accent colour. No cuts: objects slide, draw and turn into the next idea.
  - A small mascot is on screen the whole time and does the work: draws the road, flips the cards.
  - One picture for the whole idea, a road shaped like a figure eight with stops 1 to 4. The video returns to it at each step.
  - Two-line title at the top, the second line in a black box. Two or three spoken words at the bottom, the current one highlighted.
  - A timeline at the bottom with a flag on the coming step ("STEP 3?"), so viewers wait for it.
  - Ends on a before and after of a real line, then a prompt to save.
  - From the @speedy_devv reels: one "how does this work" question, a real-looking close-up of the object instead of a flat diagram, two or three words at a time with the key word boxed, and a small cartoon presenter who reacts.
  - One material for the whole video: instagram.com/reel/DgsnxjtPEEG (@softwaresolved, 29 s, 17,055 likes and 5,929 comments, posted 2026-12-08, read 2026-12-27; it asks for comments). A pile of cream blocks and one red block on black act out every line: the pile is the 953 MB, the red block is the 1.7 MB, then the blocks become a code window, bars, a counter tower and a text box. Each number is shown as an amount of blocks. Good fit for us: one prop, one accent colour, no characters.
- **Steps:** script, voice, word timings, scenes as beats, render on Actions.
- **Needs:** nearly everything exists: Remotion engine, `src/visuals`, captions, sound effects, `storyboard` workflow. New: a flat look with title box, timeline and mascot, and a synthetic voice in a reel. No cost per reel except the voice. Edge TTS is fine for a test and needs a licensed voice before monetising.
- **Risks:** 128 s is long, so aim for 40-60 s. Use our own mascot: theirs looks like Claude's. Its claim about a Science study on dopamine is not checked.
- **Verdict:** try first. It is free, repeatable and tests the whole automation. Pick an everyday object as the first topic, because that is where the big numbers are.

## C. 3D Shorts drawn in code
- **Source:** instagram.com/reel/DhIW5N_KHn6 (@segmentzerostories, 29 s, 2,388 likes 8 days after posting, 6,490 comments because it asks for one). An advert for a paid course and Claude Code skill.
- **Claim, not verified:** 72M views on 55 YouTube videos in eight weeks, 5.1M on the best-known one. We could not read the Shorts counts. The channel's four long videos show 3.4K to 427K views (YouTube, 2026-12-27).
- **What it looks like:** a detailed 3D world (trains, tanks, bridges) with flat white-faced cartoon people in it. One question per Short, about machines or war: "Why does every train carry sand?" Big yellow and white captions.
- **Steps:** script around one "why" question, a 3D scene in Three.js written by Claude, camera moves, voice, captions, render.
- **Needs:** no cost per video. Remotion can render Three.js, but we have no 3D models, characters or lighting, and that is most of the work. Renders are heavy, so they belong on Actions.
- **Risks:** the hard part is making it look good, and the reel does not show how long one scene takes.
- **Asking for quality by technique:** instagram.com/reel/DhcaMqDBh1S (@davidmedia.de, 44 s, 10,180 likes on its posting day, 2026-12-27) takes one Three.js train from toy to film look by naming a technique per step: procedural modelling, displacement, GPU instancing, PBR materials, shadow mapping, image-based lighting, slope masking, volumetric light, ray-marched smoke, GPU particles, procedural destruction. Use the list as a checklist when a scene looks cheap. Not tested by us.
- **Models:** github.com/wrong-nebula/sculta builds 3D models from short text commands and exports GLB, which Three.js reads. GPL-3.0, created 2026-12-02. Its speed and size figures are its own. Not run by us.
- **Verdict:** later. Do not buy the course. The question format is worth using now for YouTube Shorts, with the stills we already make.

## D. Moving collage from cut-out stills
- **Source:** instagram.com/reel/DhNKg-Vhml_ (@eightsenses.media, 16 s, 7,136 likes 6 days after posting, 7,185 comments because it asks for one). An advert for a paid skill.
- **What it looks like:** painted cut-outs (a playing card, a ship, a statue with a microphone) float in front of each other in a blue sky. The camera flies through them, near objects blur, and one large italic word lands on each spoken beat. The finished picture sits next to its pencil sketch.
- **Steps:** 5-6 stills from ChatGPT with plain backgrounds, cut them out, place them at different depths, move the camera, add words and voice.
- **Needs:** no cost per reel. The engine already does cut-outs, words and sound. New: a scene that places flat pictures at different depths.
- **Verdict:** later, as a second look for B or for the opening seconds of a filmed reel. Do not buy the skill.
