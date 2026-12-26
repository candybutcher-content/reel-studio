# Reel 4: Skills vs plugins vs MCPs vs APIs vs agents `LEARN`

Replaces plan reels 10 and 11 (MCP vs API, MCP vs skills vs connectors vs agents) with one reel.

## One example, the whole way through
Five friends split a pizza last night. The task: get Claude to email each friend what they owe.
Prop: an empty pizza box (the one odd prop, rule 1.6). Bill on a sticky note.

| # | Word | One-line meaning | Picture card | Real thing on screen |
|---|---|---|---|---|
| 1 | API | A door a service opens so code can ask it to do things. Every service's door is different. | A row of mismatched doors | Gmail API docs page, scroll |
| 2 | MCP | One standard plug. Someone wraps an API into tools any AI app can use. In the Claude app these show up as connectors. | Universal travel adapter | Claude settings, Gmail connector toggled on |
| 3 | Skill | A recipe file. Tells Claude *how* you want a job done. Loaded only when needed. | Recipe card | `SKILL.md` for bill splitting, three rules |
| 4 | Plugin | The box. Skills, MCPs and slash commands packed into one install you can share. | The pizza box itself | `/plugin` install screen in Claude Code |
| 5 | Agent | Claude working in a loop: reads, decides, uses tools, checks, until the job is done. | Worker with a checklist | Claude Code sending the five emails, step by step |

Order is build-up: each item needs the one before it. Agent is last because it is the payoff, the thing that uses all four.

## Script draft (about 180 words, about 53 s; cut 20% after first read-aloud)

**Hook (0-3 s)** *Visual: you slam the pizza box on the desk, frame 0. Text: "5 AI words. 1 pizza bill."*
"Skills, plugins, MCPs, APIs, agents. One pizza bill explains all five."

**Lead** "Five of us split a pizza. I want Claude to email everyone what they owe."

**1/5 API** "Gmail has an API. A door that lets code say: send this email. But every app's door is shaped different."
"So Claude can't just walk in."

**2/5 MCP** "MCP is one standard plug. Someone wraps Gmail's door into tools Claude already knows. In the Claude app, that's a connector. Plug it in, Claude can send mail."

**Re-hook** "Now here's where people mix them up."

**3/5 Skill** "Claude still doesn't know how *my* group splits bills. A skill is a recipe file. Round up, add my UPI ID, roast whoever ordered extra cheese."

**4/5 Plugin** "A plugin is the box. The skill, the Gmail plug and a slash command, one install. Send it to a friend and they have the whole setup."

**5/5 Agent** "And the agent is Claude actually doing it. Reads the bill, follows the recipe, uses the plug, sends five emails, on its own."

**Payoff** *Single summary frame, worth a screenshot.*
"API is the door. MCP is the plug. Skill is the recipe. Plugin is the box. Agent is the worker."

**CTA** "Comment STACK and I'll send you this cheat sheet. And I will see you in the next one."

## Rule checks
- Hook family: Diagnosis-style reveal with a stakes object. Not reel 3's family (comparison/stakes), so rotation holds (rule 1.5).
- Progress counter 1/5 to 5/5 keeps the open question (rule 0.4).
- Jargon explained in the same beat (rule 2.3).
- Real UI for every item (rule 0.2); picture cards only as a 0.5 s flash before each real screen.
- Layout: Split (DEC-8), you on top, card or screen below.
- Freebie for CTA: the summary frame exported as a PNG.

## Before filming
- Actually build the demo: Gmail connector on, a real `bill-split` skill, a tiny plugin wrapping it, one real agent run. Every screen must be real.
- Send one real email to a friend for the final shot, with their consent to appear (blur addresses).
