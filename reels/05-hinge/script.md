# Reel 5 — Hinge automation (v3, curated with the insta skill)

Date: 2026-11-11. 153 words, about 45.0 s at 3.4 words/s.
Raw script: the user's own (DEC-15), kept word for word except the lines listed under "Changed lines". Previous notes, references and the v2 beat table are in `script_v1.md`.
Format: DEC-14 (face, graphic with face box, full-screen graphic; something changes at least every 3 s).

## Diagnosis
- One idea: a bot that uses Hinge even though Hinge fights it. The auto mode and dashboard stay as the final escalation, not a second idea.
- Viewer's problem: boring openers. Claude is the vehicle (it writes the comment).
- Stakes: you, a bot that runs Hinge, and the handicaps: no screenshots, robotic taps.
- Proof on screen: the screenshot-blocked toast, the emulator window capture, real pressure values (150-500 vs 1.0, `docs/anti-bot.md`), a generated comment on a mock profile, the real dashboard (`assets/dashboard_empty.png`), the GitHub repo card.
- Payoff: the comment written from the actual profile, then auto mode filling the daily cap of 5.

## Persistent hook
- Top-corner red LED stopwatch "BOT RUNNING 00:00:00", ticking from frame 0 and freezing on the sign-off.
- Checklist with 4 empty slots, filling one per step: 1 SEE THE SCREEN, 2 USE THE APP, 3 WRITE THE OPENER, 4 RUN ON ITS OWN.
- "LIKES TODAY 0/5" counter, shown from the hook, ticks to 5/5 on the auto mode beat (5 is the tool's real default cap).

## Hook options
1. **Recommended. Diagnosis + wall.**
   - Spoken: "Your Hinge openers are boring. So I built a bot that writes them. But Hinge won't let it take a screenshot."
   - Visual: a mock chat on frame 0 with a "hey" bubble sliding up and wilting, face box below.
   - Text: SENT: "hey"
   - Why: it starts on the viewer's problem (1.4), plants the main question ("how does a bot that can't see write openers?") by 2.9 s, and the "boring openers" line at 25 s becomes a callback.
2. **Puzzle (curiosity gap).**
   - Spoken: "Hinge won't even let you take a screenshot. So how did I build a bot that uses it?"
   - Visual: shutter flash on frame 0, the phone goes black, the Android toast pops.
   - Text: 0 SCREENSHOTS. 1 BOT.
   - Note: about the build, not the viewer (1.4 partial). Body joins at "First, I had to find another way to see the screen."
3. **Result first (self-proving).**
   - Spoken: "This opener was written by a bot." then "But Hinge won't let it take a screenshot."
   - Visual: a comment typing itself onto a mock profile on frame 0.
   - Text: 0 WORDS TYPED BY ME
   - Body joins at "So I had to find another way to see the screen."
4. **Stakes.**
   - Spoken: "I gave my Hinge to a bot. It had one problem: it couldn't see."
   - Visual: the stopwatch slams in and starts, the phone slides out of frame.
   - Text: BOT RUNNING 00:00
   - Body joins at "So I had to find another way to see the screen."

None of these uses the comparison family of reel 2. Hooks 1-3 are distinct enough to ship as trial reels (DEC-13): only the first 3-6 s differ.

## Beats (hook 1)

| Time | Spoken | Opens / closes | Shot | Text | SFX |
|---|---|---|---|---|---|
| 0.0-1.5 | "Your Hinge openers are boring." | Opens: so what's the fix? | Graphic + face box. Lean into the lens on frame 0. "hey" bubble slides up and wilts. Stopwatch and empty checklist slam in | SENT: "**hey**" | thud on frame 0 |
| 1.5-3.8 | "So I built a bot that writes them." | Opens MAIN: a bot writes my openers? How? | Face, punch-in 110% (cut at 1.5 s) | **BOT**-WRITTEN OPENERS | whoosh on punch |
| 3.8-6.2 | "But Hinge won't let it take a screenshot." | Opens: then how does it see anything? | Full graphic. Shutter flash, phone goes black, toast "Taking screenshots isn't allowed by the app" | SCREENSHOTS **BLOCKED** | pop on toast |
| 6.2-9.4 | "So I had to find another way to see the screen." | Keeps open: how does it see? | Graphic + face box. Eye icon slashed, "0 px" tag. Checklist line 1 types in | THE BOT IS **BLIND** | pop on checklist |
| 9.4-15.0 | "To get around it, I run Hinge in an Android emulator, and grab the screen from outside the phone." | Closes: how does it see | Full graphic. Phone drops into a Windows window (real emulator title bar), capture box sweeps over it at ~12 s, frame lands as a PNG at ~14 s | **EMULATOR** = PHONE ON YOUR PC | whoosh on drop, click on capture, pop on PNG |
| 15.0-18.2 | "Now the bot can see. But can it actually use the app?" | Opens: can it tap like a human? | Face. Eye pops on "see", "?" on "use". Checklist 1 ticks | SEES ✓ TAPS **?** | pop on eye, pop on tick |
| 18.2-19.4 | "I mapped the interface" | Keeps open | Full graphic. Boxes snap onto photo, prompt, like, skip, comment. Checklist line 2 types in | EVERY BUTTON **MAPPED** | pop per box, staggered |
| 19.4-23.2 | "and built a touchscreen simulation that mimics actual finger movements, not just robotic taps." | Closes: can it use the app | Full graphic split race. Robot: identical dots, pressure 1.0, straight line. Finger: oval contacts, curved swipe from the thumb rest spot | ROBOT vs **FINGER** + tag PRESSURE 150-500 | tick on every tap |
| 23.2-25.0 | "And then comes my favourite part." | Opens: what's better than that? | Face, zoom out. Checklist 2 ticks, line 3 types in | WRITE THE **OPENER** | whoosh on zoom |
| 25.0-27.1 | "Instead of sending boring openers like 'Hey'," | Callback to the hook | Full graphic. The frame-0 "hey" bubble returns and gets stamped | **SNOOZE** stamp | meme sting (only one in the reel) |
| 27.1-33.0 | "I connected Claude, which looks at someone's photos and prompts and generates a comment based on their actual profile." | Closes MAIN, part 1: the bot writes a real opener | Graphic + face box. Scan beam over a mock profile (27-29.5 s), tags pop on photo and prompt, 0.3 s freeze at 30.0 s, comment types out letter by letter from 31 s. Clay circle on the profile detail the comment uses. Checklist 3 ticks | IT **READS** THE PROFILE FIRST | pop on tags, rise 30.0-31.0, click while typing |
| 33.0-36.8 | "It even has an auto mode and a live dashboard to control everything." | Closes MAIN and the counter: it runs on its own | Full graphic. Real dashboard, clay circle on Mode, flips Ask me to Auto, LIKES TODAY ticks 0/5 to 5/5. Checklist line 4 types and ticks | AUTO MODE: **ON** + tag 5 / DAY | click on toggle, pop per like |
| 36.8-41.5 | "This is just V1, and I've open-sourced the entire thing. The repo is in the caption." | Opens: what's in V2? | Full graphic. V1 stamp, GitHub repo card slides in, MIT tag, arrow down to the caption, ghost "V2?" tag | **FREE** REPO ↓ CAPTION | pop on stamp, whoosh on card |
| 41.5-45.0 | "Follow for more builds like this. See you in the next one." | CTA | Graphic + face box (same layout as frame 0). Follow pill flips, stopwatch freezes, sign-off as a clay caption, punch on "next one". Last 0.3 s: the empty chat from frame 0, so it loops to the "hey" bubble | (sign-off caption) | ding on Follow pill |

Shot mix: 14 shots, 4 graphic + face box, 3 face, 7 full-screen graphic. No two face shots in a row, and no bare face over 3 s without a pop on it.
Punches/zooms: 1.5 s, 23.2 s, 44 s (3, within the 3-4 limit). Pattern break: 0.3 s freeze at 30.0 s before the comment types.

## Filming notes
- One continuous take of the whole script, chest-up wide framing, so the edit can punch in for face shots and crop for the face box.
- Same set and front light as reel 2, clip-on mic, full phone resolution (reel 1's 478x850 raw capped quality).
- Gestures: lean into the lens already moving on frame 0; point at yourself on "I built"; point at your own eye on "see the screen"; mime a two-finger tap on "use the app"; eyebrows up on "favourite part"; point down on "the repo is in the caption".
- Still needed: a screen recording of the emulator window with Hinge running (for 9.4-15.0 s). All profiles shown are mocks; the automation's `people/` folder holds strangers' photos and must not appear.

## Post
- Caption line 1: "Hinge won't let you screenshot. My bot reads the profile anyway, then writes the opener. Repo below."
- Then:
  - Runs Hinge in an Android emulator and grabs the window from outside the phone.
  - Taps with finger-like pressure and curved swipes, not identical dots.
  - Claude reads the photos and prompts, then writes a comment about that profile.
  - Auto mode stops at 5 likes a day. Repo: <link>
- Hashtags: #claudecode #claudeai #vibecoding #automation #python
- Cover (DEC-9): "I BOTTED HINGE"

## Gate results
Pre-render checklist (rulebook section 10), checked on the plan:
- PASS Frame 0 moves and is recognisable (lean-in plus the chat bubble).
- PASS First spoken word by 0.5 s and it is the subject ("Your Hinge openers").
- PASS Hook text by 1.5 s; topic clear by 1.5 s.
- PASS Hook is about the viewer's problem (hook 1 only; hook 2 is partial).
- PASS Visual, spoken and text hooks differ.
- PASS First cut by 2.5 s (1.5 s).
- PASS Proof within 3 s of the first claim (toast at 3.8 s for the screenshot claim; the "hey" bubble from 0 s for "boring").
- PASS Progress device: stopwatch, checklist and likes counter.
- PASS Re-hook between every two value beats ("So I had to find...", "Now the bot can see. But...", "And then comes my favourite part").
- PASS Best item last (comment, then auto mode closing the counter).
- PASS (plan) Nothing static over 2.5 s. Re-check on the render at 12 fps.
- PASS (plan) Captions word-synced, one clay word per line, safe zone, not over the face. Re-check on the render.
- PASS Mute pass: the on-screen text alone tells the story (blocked, blind, emulator, taps, reads the profile, auto on, free repo).
- PASS SFX on fixed jobs only, riser before the payoff. The glitch sound in storyboard v2 is not in the palette and is replaced by pop.
- PASS No banned openers or AI phrasing. "Not just robotic taps" is kept: it is concrete and shown on screen, not a crutch contrast.
- PASS One CTA (Follow). "The repo is in the caption" is information; the ending is the user's (DEC-15).
- N/A Caption keyword: no comment-keyword CTA (DEC-15). 5 hashtags: PASS. Cover: rendered after the edit.

Hook-chain checks:
- PASS Every beat has an "Opens" entry, except the CTA.
- PASS No gap over 5 s without a new question. The two long lines (9.4-15.0, 27.1-33.0) carry visual hooks inside them (capture sweep at 12 s, freeze and typing at 30-31 s).
- PASS Main question planted by 2.9 s ("bot") and closed at 27-37 s, in the last third.
- PASS Every loop closed before the CTA; "V2?" is left open on purpose for the Follow.
- PASS Best item last.
- PASS Length 45.0 s, top of the 30-45 s range.
- PASS User's wording kept in 12 of 14 lines.

## Open questions
- Say "Claude" instead of "vision model"? The bot's default provider is `claude-cli`, so it is true, and it ties the reel to the channel.
- At 45.0 s the reel sits at the top of the range. Optional trim: "It even has an auto mode and a live dashboard to control everything." to "It even runs itself on auto mode." (about 43 s).
- Ship hooks 1-3 as trial reels (DEC-13)?
