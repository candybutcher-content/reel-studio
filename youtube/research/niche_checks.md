# Niche checks

Run 2026-11-11 with `trend.py` (args: sp filter, min seconds, max seconds, results per query, queries). Raw rows in data/chess_*.json and data/eng_*.json. Search order is relevance, so this is a sample of what YouTube surfaces, not a true trending chart.

## Chess Shorts (12 queries, under 3 min)
| Window | Videos | Median views | Over 1M |
|---|---|---|---|
| Uploaded this month | 41 | 48.6k | 0 |
| Uploaded this year | 42 | 82.3k | 4 |

Top this year: Big Brain Chess "X Shaped Chess Puzzle" 24.6M (62s), BlobbyClips "Chess Interrogation Showdown" 18.8M (19s), Chess baaz "Bishop + Rook = rocks 2" 2.6M (7s), Sahil Tickoo "Chess puzzle that will shock you" 1.07M (157s).
Top this month: Chesswithroshan.1 "UNO REVERSE IN CHESS" 598k (12s), Manan mp3 Live 317k, CyberChess 216k.
Formats that win: 7-15s "brilliant move / why?" clips posted in bulk (CyberChess has 12+ near-identical ones), 1-2.5 min "puzzle to filter geniuses" with a challenge to the viewer, comedy skits (Duolingo chess dialogues 310k).

## Engineering explainers, 3:20-6:40 min (12 queries)
| Window | Videos | Median views | Over 1M |
|---|---|---|---|
| Uploaded this year | 133 | 448 | 3 |
| All time, sorted by views | 68 | 6.4M | 65 |

Top this year: SKYBORN BUILDS bridge construction 2.1M, Vizuara vLLM inference 1.6M, Branch Education microSD 1.5M, Simple Things "Why do cars have shark fins" 817k, TED-Ed tariffs 787k, Linus3d turboprop 321k.
Top all time: Sabin Civil Engineering manual transmission 48.6M and jet engine 41.7M, Lego gear train 41.2M, Sabin train wheel shape 32M, TED-Ed solar panels 27M, Jared Owen escalator 19.9M.
Signal: the format has a proven ceiling, but most new uploads get almost no views. The winners are established animated channels (Sabin, Jared Owen, Branch Education, TED-Ed) and "why does everyday thing X look like that" titles.

## Kids songs and nursery rhymes (12 queries)
Queries: nursery rhymes, kids songs, kindergarten songs, baby songs, abc song, wheels on the bus, baby shark, johny johny yes papa, phonics song, counting song for kids, kids rhymes shorts, lullaby for babies.

| Window | Videos | Median views | Over 1M | Over 100M |
|---|---|---|---|---|
| Shorts (under 3 min), uploaded this year | 310 | 1.98M | 187 | 11 |
| 4-21 min, uploaded this year | 377 | 1.44M | 210 | 4 |
| All time, sorted by views | 293 | 623M | 292 | 267 |

Top Shorts this year: Doctor Sophia "Learn to Count 1-10 with Brush Your Teeth" 593M (20s), LooLoo Kids "Johny Johny Yes Papa - Learn Colors" 457M, Famfam Kids "ABC Song OPQRSTUVWXYZ" 428M (22s), Hunny Bunny Kids "ABC with playdoh" 328M (11s), Sierra & Rhia FAM "Wheels on the bus" 321M (15s), Joyful Jingles "Number Song 1-10" 249M (15s), Dominoki "Traffic lights" 144M (12s), Numberblocks 7 times table 101M.
Top 4-21 min this year: Dudi TV "Duri Duri Dum Dum" dance 204M, LooLoo Kids rhyme medleys 169M and 151M, infobells Telugu rhymes 153M, Lalafun "Baa Baa" 74M, Danny Go! STEM brain break 70M.
All time: Pinkfong Baby Shark Dance 17.5B, Cocomelon Wheels on the Bus 9.7B and Bath Song 7.7B, LooLoo Johny Johny 7.3B, ChuChu TV phonics 7.1B. Cocomelon holds 64 of the top 293.
Formats that win: 10-25s Shorts on one learning target (count 1-10, ABC, colors, traffic lights), 3D animated characters; long videos are rhyme medleys; regional-language rhymes (Telugu, Hindi, German) reach 100M+.
Signal: by far the largest audience of any niche checked (median Short this year ~2M). Many 2026 winners are small, unfamiliar channels. Caveat: YouTube marks this content "made for kids", which disables comments and personalized ads, so revenue per view is much lower than adult niches.

## Niche comparison, same method (run 2026-11-11)
8 queries per niche, 30 results per query, YouTube relevance order. "Long" = 4-21 min uploaded this year (`EgQIBRgD`). "Shorts" = under 3 min uploaded this year (`EgQIBRgB`). Raw rows: data/<niche>_long_year.json, _short_year.json, _alltime.json. Medians are of what search surfaces, so they lean toward winners, but every niche is measured the same way.

| Niche | Long n | Long median | Long p75 | Long over 1M | Shorts n | Shorts median | Shorts p75 |
|---|---|---|---|---|---|---|---|
| Kids songs (12 queries, 40 each) | 377 | 1.44M | - | 210 | 310 | 1.98M | - |
| History | 214 | 220k | 948k | 50 | 10 | 40k | 117k |
| Explained (general) | 234 | 213k | 776k | 46 | 30 | 4k | 187k |
| Survival stories | 187 | 151k | 601k | 31 | 69 | 4k | 1.08M |
| Unsolved mystery / true crime | 177 | 143k | 634k | 31 | 96 | 3k | 24k |
| Health and wellness | 234 | 106k | 520k | 43 | 98 | 1k | 80k |
| Aviation breakdowns | 175 | 90k | 385k | 26 | 143 | 54k | 406k |
| Real estate | 228 | 23k | 92k | 8 | 85 | 6k | 40k |
| Geography | 233 | 4k | 102k | 10 | 62 | 2k | 35k |
| Tech news / hacks | 218 | 2k | 92k | 15 | 148 | 0.4k | 17k |
| Chess Shorts (12 queries, 40 each) | - | - | - | - | 42 | 82k | - |
| Engineering 3:20-6:40 (12 queries, 40 each) | 133 | 0.4k | - | 3 | - | - | - |

Top this year per niche:
- History: Ink Explainer "What Did Ancient Humans Actually Do All Day?" 18.7M (11m); Kurzgesagt first civilization 12.1M; Göbekli Tepe 9.6M; "Ancient Technologies We Still Can't Explain" 7.9M.
- Explained: Doctor Mike peptides 8.5M; Kurzgesagt Ozempic 7.1M; MKBHD "Whoop Killer" 6.5M; "Every Mental Disorder Explained" 6.1M.
- Survival: Fossil "How Long You'd Last in Every Prehistoric Era" 12.6M; Ghibli Arni glass house zombie 7.6M; Nobody Gets In supermarket 3.8M; "How Long You'd Last in Every Prehistoric Ocean" 3.6M. Shorts: Roblox survival animation 65M.
- Mystery: EWU Crime Storytime "Killer Realizes He's Been Caught 40 Years Later" 6.2M; EWU Bodycam cold cases 4.8M and 4.7M. Shorts: MrBallen 7.6M, SVU clip 9.1M.
- Health: Doctor Mike peptides 8.5M; Think Science "What Happens To Your Body When You Eat Once A Day (Hour By Hour)" 7.1M; Kurzgesagt "The Fat Problem" 4.8M; Jeremy Ethier fat loss 4.8M and 4.3M.
- Aviation: Pilot Debrief "Shocking New Details in Deadly Learjet Crash!" 5.8M; TALEYE "Last 77 Seconds of the Florida Learjet 60" 4.4M; New York Post pilot breakdown 4.7M. Shorts: Professor Of How 3D crash reconstructions 21M and 7.5M.
- Real estate: Architectural Digest celebrity home 6.2M; Logical Money "Renting Vs Buying - The Real Math" 2.0M; China real estate collapse 1.5M.
- Geography: Dhruv Rathee India overpopulation 9.9M; debt crisis 2.3M; "The Alps Explained" 2.0M; "Why No Other Country is Like Chile" 1.7M.
- Tech news: "Most Dangerous Computer Viruses Explained" 6.0M; voidzilla "the largest hack. ever." 2.6M; "Why Hasn't The AI Bubble Burst (Yet)?" 2.5M.

Cross-check: the Florida Learjet 60 crash (2026-11-01) that Gloam covered at 33k got 5.8M (Pilot Debrief) and 4.4M (TALEYE). The story had demand; pilot-expert channels won it.
