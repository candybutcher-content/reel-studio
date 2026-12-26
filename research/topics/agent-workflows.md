# To Experiment

Ideas pulled from 8 Instagram reels (see `reels.txt`). Try one at a time and decide whether it stays in the daily workflow.

Sources: reel 1 is by @nikhilswe. Reels 2–8 are Thomas Kim's 7-part series "How to Become a 10x AI-Native Developer".

---

## Terminal and session setup (reel 1)

- [ ] **Fast terminal.** Use Ghostty or Alacritty instead of Terminal.app or iTerm. The claim is that the slower terminals lag and leak memory during long Claude Code sessions.
- [ ] **Run agents inside tmux.** Sessions keep running when you close the laptop or disconnect. He runs tmux on a devbox so agents keep working while he commutes or sleeps.
- [ ] **Agent multiplexer.** Use Herder or cmux to manage all agents in one place instead of switching between terminal tabs. Both ship with tmux built in.
- [ ] **Agents talk to each other.** Use tmux paste, herder paste or "firstmate" to send messages between agents. A lead agent directs the implementer agents, and you only talk to the lead ("loop engineering").
- [ ] **Daily planner session.** One session pulls tasks from Jira, Gmail and Slack. It knows which agent is working on what and starts the day by checking in with each of them.

## Verification skills (reel 2, ep 1)

- [ ] **Write verification skills.** These are detailed instructions that teach the model how to use and test each part of your app with browser or computer use. The model then tests its own changes instead of you testing by hand.
- [ ] **Keep them up to date.** Before each PR, run "create verification skill" and "maintain verification skill". He uses the pstack plugin for both.
- [ ] **Proof artifacts.** Cursor and Devin cloud agents record their test runs and send screenshots and videos. Review the proof, not the code.
- Motto: "verification is all you need."

## Autonomous write → test → merge (reel 3, ep 2)

Use this only for small changes with a clear before and after state, such as bug fixes and error fixes.

- [ ] Step 1: Give the agent full context. It must **reproduce the original bug** using real production data cloned into a local instance.
- [ ] Step 2: Fix the bug against that same real data, not dummy data.
- [ ] Step 3: Run the verification skills on a real local dev instance and attach screenshots to the PR as proof.
- [ ] Step 4: Have **2 other models review** the PR. Merge only when the implementer and both reviewers agree.
- His argument: this is the same trust you give a colleague who reviews your PR.

## Cloud agents instead of git worktrees (reel 4, ep 3)

- [ ] Worktrees isolate the code but still share local resources. For example, one local Supabase database means parallel schema changes overwrite each other.
- [ ] **Cloud agents** (Cursor, Devin) each get their own virtual machine with its own desktop, database and dev instance, so there's no limit on parallel tasks.

## 24/7 on-call AI engineer (reel 5, ep 4)

- [ ] An error tracker (PostHog) catches an error and sends it to an "error fix" bot.
- [ ] The bot starts a cloud agent, which:
  1. reproduces the error in its own environment,
  2. fixes it using the production data that caused it,
  3. verifies the fix with the verification skills,
  4. judges the risk: a small one-off fix merges on its own, and a large architectural fix asks a human for review,
  5. gets reviewed by other models before merging. His split: Grok 4.7 implements, and GPT 6.1 and Opus 5.5 review.
- His trade-off: three model subscriptions cost less than hiring an engineer. It's not perfect, but neither are humans.

## Keeping AI code from bloating (reel 6, ep 5)

Combine these into **one command that runs on every PR**:

- [ ] **ponytail** (ponytail.dev). The "senior engineer who fixes it with 2 lines" skill: removes bloat, flags bad design patterns, simplifies. (Already installed here.)
- [ ] **pstack** skills: no-comments, TypeScript best practices, unslop. pstack is a plugin made by "potato" on X, and he says it powers about 90% of his PRs.
- [ ] **Thermonuclear code quality review** skill, from the Cursor / SpaceX AI team.

## Prompting for one-shot features (reel 7, ep 6)

- [ ] Write every prompt with three sections:
  1. **Task:** the feature or bug fix.
  2. **Context:** every file reference, design doc and other material that might help.
  3. **Verification scenarios:** the list of checks and edge cases that must pass before the task counts as done. He calls this the most important section.
- [ ] Spend 15–30 minutes on the prompt, like writing a thorough ticket for a junior engineer. The engineering work moves up front.
- Why: vague prompts waste tokens, and you lose track of what is being built.
- Quote (from a Claude Code creator): "I'm most afraid of us eating the productivity gains of agents by just becoming lazier."

## His stack as of Oct 2026 (reel 8, ep 7)

- [ ] Grok Bot with Cursor cloud agents as the on-call engineer.
- [ ] Opus 5.5 for main feature work. He says it has the most generous usage limits of the frontier models.
- [ ] **T3 Code**: an open-source tool for using several models (Google, Grok, Claude, OpenAI) in one place.
- He admits he can't really tell GPT 6.1, Opus 5.5 and Grok 4.7 apart in practice.

---

## Common thread

The human's job moves from writing and testing code to **designing the system that checks the code**: verification skills, reproduction with real data, review by several models, merge rules based on risk, and detailed prompts written up front.
