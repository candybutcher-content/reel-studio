---
name: insta
description: Turn the user's raw reel script into a finished, attention-holding reel plan for the santa.claude Instagram channel, built as a chain of hooks from frame 0 to the CTA. It works through the channel rulebook, the hook library and the raw reel research in a fixed order. Use when the user says "/insta", pastes a raw script or idea for a reel, or asks to curate, tighten, hook up or plan a reel.
---

# insta

Input: the user's raw script (pasted text or a file path), plus optionally a reel number or topic.
Output: `reels/NN-<slug>/script.md`, a curated script with a shot plan, hook options and the Instagram post, plus a short report in chat.

Run every step in order and skip none. Each step's output feeds the next one.

## Step 1: Load the rules (read each file in full, in this order)

1. `reels/reel_rules.md`: the rulebook. Sections 0-10 are binding.
2. `shared/hooks_library.md`: every hook, re-hook and visual hook template.
3. Section 11 of `reels/reel_rules.md`: channel decisions. A DEC overrides the rulebook where they conflict. In particular:
   - DEC-14 replaces rulebook section 4.2 (Peek/Split).
   - DEC-12 sets the sign-off.
   - DEC-5 says no music in the render.
   - DEC-9 says every reel needs a cover.
   - DEC-15 is the lesson that the user rejects scripts that sound too technical.
4. `reels/scorecard.md`: what reels 1 and 2 got wrong. Do not repeat it.
5. The research notes of the 1-2 studied reels closest in format to this one, from `reels/research/<id>.md`. Pick them from the source tags in the rulebook: a list reel, a build/challenge reel or an explainer.
6. The most recent `reels/*/script.md` or `storyboard.md`. Use it as the output format, and note which hook family it used.
7. `shared/lessons.md`: measured results from all video work. Use what fits this reel; "Seen" lines are direction, not proof.

## Step 2: Diagnose the raw script

Write down, before changing anything:
- **The one idea.** If there are two ideas, say so and keep the stronger one. Park the other as a future reel.
- **The viewer's task or problem**, with Claude as the vehicle (rulebook 1.4).
- **Stakes:** person, goal, number or deadline, handicap (2.1).
- **The proof** that can go on screen, and the payoff moment.
- **Length:** word count, and seconds = words / 3.4. Target 30-45 s for teaching reels and 15-30 s for one tip. If the script is too long, list which lines to cut.

## Step 3: Build the hook chain

This is the core of the skill. The reel is hooks after hooks: from frame 0 to the CTA, the viewer always holds at least one open question.

Split the script into beats of 2-5 s. For each beat, record:
- **Opens:** the question this beat plants (for example "how does it see the screen?").
- **Closes:** which earlier question it answers, if any.
- **Hook device:** spoken re-hook, visual hook, number tag, progress device step or a pattern break.

Chain rules (all must hold):
- The next loop opens before the current one closes. A payoff line also sets up the next question, using a but/therefore join (2.3).
- No more than 5 s of speech without a new question, a re-hook line or a visual hook. That is tighter than the rulebook's 4-15 s, and this skill uses the tighter number.
- One main question is planted in the first 3 s. It is answered only in the last third.
- Points are ranked: second-strongest first, strongest last (2.1).
- Every loop opened gets closed before the CTA. No promise goes unpaid (1.7).
- A progress device (stopwatch, checklist, counter, "1/3") runs the whole reel, so there is a visual open question even in the quiet beats (DEC-14, 4.3).
- Re-hook lines come from `shared/hooks_library.md`, remixed: keep the structure and swap the power words. Never repeat the same re-hook within a reel.

## Step 4: Curate the script, keeping the user's voice

- Keep the user's own words wherever a line passes the rules. Change only lines that fail a rule or break the chain. The user rewrote a Claude-written script that sounded too technical (DEC-15), so make the fewest edits, in plain spoken English.
- Apply 2.3 line by line:
  - but/therefore joins
  - long/short rhythm
  - specific real numbers (never invent a number)
  - jargon explained in the same beat
  - never mention "this video"
  - the three tests per line
- Remove banned openers (1.8) and banned phrasing (2.3).
- End on the one CTA (section 7), then the sign-off from DEC-12. If the user's script has its own ending, the user's ending wins.
- Write the hook last, once the body is settled (2.3).

## Step 5: Hook options

Give 3-5 opening hooks. Each one:
- comes from a different family in 1.5, and none repeats the family of the previous reel
- states its three layers, which do not say the same words (1.2): the visual hook (what moves on frame 0), the spoken line (first word by 0.5 s, and it is the subject) and the on-screen text (7 words or fewer)
- meets the timing in 1.1 and passes "clear, then curious" (1.3)

Mark one as recommended, with a one-line reason. If the hooks are strong candidates for an A/B test, say they can ship as trial reels (DEC-13).

## Step 6: Shot plan (DEC-14 format)

For each beat, write:
- **Time.**
- **Spoken line.**
- **Shot type:** face, graphic with face box, or full-screen graphic. Rotate them. Never hold a bare face shot for more than 3 s.
- **On-screen text:** 7 words or fewer, one clay `#D97757` keyword, inside the safe zone (section 5).
- **What moves:** something changes at least every 3 s (user rule, DEC-14), and every 1.5-2.5 s where possible (4.1).
- **Proof markup or number tag**, when the beat has proof or a number (4.5).
- **SFX:** only from the fixed palette in section 6, each sound on its fixed job, with a riser before the payoff.
- **Zoom or punch:** follow the limits in 4.4.

Also add:
- one pattern break per reel (0.3 s of silence or a freeze before the reveal)
- a last frame that matches the first frame, so the reel loops
- filming notes from section 3: one take, the framing, and where to gesture

## Step 7: Instagram post (section 8)

- Caption line 1 is a second hook, about 125 characters, carrying the keyword if the CTA uses one.
- 2-4 lines of value.
- Exactly 5 hashtags.
- A cover of 3-5 words (DEC-9).

## Step 8: Gate

Run the pre-render checklist (section 10) plus these hook-chain checks on the plan:
- [ ] Every beat has an "Opens" entry, except the CTA.
- [ ] No gap longer than 5 s without a new question.
- [ ] The main question is answered in the last third.
- [ ] Every loop is closed.
- [ ] The best item comes last.
- [ ] The spoken length at 3.4 words/s matches the target.
- [ ] The user's wording is kept wherever it passed.

Print PASS or FAIL per item. Fix every FAIL and re-run until everything passes. Only then write the file.

## Step 9: Write and report

Write `reels/NN-<slug>/script.md`:
- NN is the next free number in `reels/`, unless the user gave one.
- Do not overwrite an existing file. Save the old one as `script_v1.md` first.

Sections, in this order:
1. Header: date, word count, seconds.
2. Persistent hook (the progress device).
3. Hook options.
4. Beats table: time, spoken, opens/closes, shot, text, SFX.
5. Filming notes.
6. Post.
7. Gate results.
8. Open questions.

In chat, show only:
- the recommended hook and the other options
- each changed line as before, then after, then the rule that forced the change
- the final spoken script as one block
- the gate result
- open questions, such as missing proof or a number to confirm

Do not record, render or build a storyboard in this skill. Offer the `reel-edit` skill as the next step once the take is recorded: it cuts the footage and storyboards the beats from this script.
