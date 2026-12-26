# Architecture

You talk to a camera. Claude makes the editing decisions, plain Python does the measurable work, Remotion draws the pictures, and GitHub Actions does the heavy computing. You approve at two points: the rough cut and the storyboard.

```mermaid
flowchart TB
  idea["Script (reels/NAME)"] --> board0["Storyboard preview before filming"]
  board0 --> film["You film one take"]

  subgraph PC["Your computer: decisions and review"]
    film --> cut["Rough cut<br/>cut.py + takes.py<br/>drops pauses, fillers, worse takes"]
    cut --> ok1{{"You approve the cut"}}
    ok1 --> plan["Claude plans the beats<br/>board.json, tied to spoken words"]
    style["Look<br/>styles/*.json"] --> plan
    ref["Reel you like<br/>study.py measures its style"] --> style
    plan --> player["Player<br/>server.py + player.html<br/>live preview, notes, look sliders"]
    player --> ok2{{"You approve the storyboard"}}
    ok2 -- "notes" --> plan
    final["final.mp4"] --> music["music.py ranks songs"]
  end

  subgraph CLOUD["GitHub Actions, private repo reel-footage"]
    whisper["Whisper<br/>words with times"]
    person["MediaPipe, person.py<br/>face position, cutout"]
    remotion["Remotion, engine/<br/>one cached clip per beat"]
    check["check.py<br/>loudness, black, freeze, cutout"]
    whisper --> person --> remotion --> check
  end

  film -- "cloud NAME cut" --> whisper
  whisper --> cut
  ok2 -- "cloud NAME render" --> person
  check -- "pull NAME" --> final

  music --> post["You post it and add the song in Instagram"]
  post --> insights["morning.py reads Instagram numbers<br/>Hermes sends them on WhatsApp"]
  insights -. "what to film next" .-> idea
```

## Repositories

| Repo | Visibility | Holds |
|---|---|---|
| `reel-studio` | public | editor, engine, looks, rules, scripts, tests |
| `reel-footage` | private | one workflow that cuts and renders real footage |
| `hermes` | public | WhatsApp agent that delivers the daily numbers |

## State of each part

| Part | State on 2026-12-26 |
|---|---|
| Rough cut, take choice | Tested on two old raw recordings. No newly filmed reel yet. |
| Storyboard, looks, cutouts, render, check | One real reel re-edited from start to finish. |
| Preview before filming | Works for reels 3 and 4. |
| Style study | Measured on three reels. No reel has been made from a studied style yet. |
| Song suggestion | Told singing from instrumental on 13 of 13 songs. Fit and volume are not checked by ear. |
| Instagram numbers | Built and scheduled, but no Instagram account is connected yet. |
