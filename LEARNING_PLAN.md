# 2-Day Claude Code Learning Plan — Feature Tour

## Context

You're brand new to Claude Code and want a structured way to learn it over today (2026-06-25) and tomorrow, working from VSCode with this `claude_code_testing` repo as a safe sandbox. You want broad coverage — core workflows, the GitHub integration, building a small project, and the power/automation features — in a **breadth-first feature tour**: walk each capability deliberately, one at a time, so you finish with a working mental map of what Claude Code can do.

This repo starts essentially empty (just a README), which is ideal: nothing to break, and most exercises will *create* the very files you'll then learn to manage. This `LEARNING_PLAN.md` is itself the first artifact — created, committed, and PR'd as the opening exercise.

---

## How to use this plan

- Each block below is a feature to try. Do them roughly in order — later ones build on earlier ones.
- Commands you type into the Claude Code prompt start with `/` (slash commands) or are plain English.
- A `!` prefix runs a shell command in-session (e.g. `! git status`) so output lands in the chat.
- Check the boxes (`- [ ]` → `- [x]`) as you go. Don't rush — the goal is recognition, not speed.

---

## DAY 1 — Core workflows + GitHub integration

### Block 0: Prerequisites & GitHub connection check (15 min) — do this first
The GitHub blocks later (Block 6, plus `/review`) can't run without a connection and a remote. Wire this up before you start, or at least before Block 6.
- [x] Confirm a GitHub connection exists. Ask: *"Who am I on GitHub?"* — this works if **either** (a) GitHub MCP tools like `get_me` are connected, **or** (b) the `gh` CLI is installed and authenticated (`! gh auth status`). ✅ Both connected — user is `karimhbadrshl`.
- [ ] If neither is set up: in your local VSCode, connect the GitHub MCP server (or run `gh auth login`). The `/security-review` and `/review` PR exercises depend on one of these.
- [x] Ensure the repo has a remote: `! git remote -v`. ✅ `origin` → claude_code_testing. If it's empty, create/link a GitHub repo — `! gh repo create` for a new one, or `! git remote add origin <url>` to attach an existing one.

> Note: a cloud/remote Claude Code session may have none of these (no `gh`, no GitHub MCP, no remote). Block 0 is where you wire them up — most naturally from your local VSCode.

### Block 1: Orientation (15 min) — ✅ done
- [x] Type `/help` to see built-in commands.
- [x] Type `/config` to view settings (theme, model). Try toggling the theme. ✅ Also tried `/color` (orange) and `/context` (token-usage breakdown — ~4% used).
- [x] Try `/fast` to toggle fast mode (Opus with faster output) and notice the difference.
- [x] Ask: *"What can you do in this repo?"* — get a feel for conversational interaction.

### Block 2: The everyday edit loop (45 min) — ✅ done
- [x] Ask Claude to **create a small file**, e.g. *"Create a Python script `hello.py` that prints a greeting with the current time."*
- [x] Ask it to **modify** that file (add an argument, change formatting). Watch how it reads before editing. ✅ Added `sys.argv` name argument.
- [x] Ask it to **explain** a piece of its own code.
- [x] Intentionally introduce a bug, then ask Claude to **find and fix** it. ✅ IndexError demo.
- [x] Try `! python hello.py` to run code in-session. ✅ Note: interpreter is `py` on this machine, not `python`.

### Block 3: Search & navigation (20 min) — ✅ done
- [x] Ask broad questions like *"Where is X defined?"* or *"Find all files that mention greeting."* ✅ Found `greet` at hello.py:7; 4 "greeting" hits across 2 files.
- [x] Notice it uses Grep/Glob/Explore rather than guessing. This scales to big repos later.

### Block 4: Plan mode (20 min) — ✅ done
- [x] Ask for something multi-step (e.g. *"Plan a small CLI to-do app"*) and watch it use **plan mode** — exactly the mode that produced this file. ✅ Entered real plan mode via Shift+Tab; plan approved.
- [x] Learn the rhythm: it researches, asks questions, writes a plan, then waits for your approval before touching code.

### Block 5: Git basics through Claude (30 min) — ✅ done
- [x] `! git status` and `! git log --oneline` to see state.
- [x] Ask Claude to **commit** your new files with a good message (it'll branch first if needed). ✅ Branch `add-hello-and-todo-cli`, commit 6f35ea5; added .gitignore for todos.txt.
- [x] Review the diff it shows before approving.

### Block 6: GitHub integration — the main event (60 min) — ✅ done
Requires Block 0 to be green. Walk these end-to-end:
- [x] Re-confirm the connection: *"Who am I on GitHub?"* (uses `get_me` or `gh`).
- [x] Ask Claude to **create a feature branch** and make a small change on it.
- [x] Ask it to **open a Pull Request** with a title and body. ✅ PR #2.
- [x] Try `/review` on the PR to get an AI code review. ✅ Came back clean; surfaced 1 minor note.
- [x] Explore reading issues/PRs: *"List open issues/PRs in this repo."*
- [x] Optional: ask Claude to **create an issue**, then **reference and close it** from a commit/PR. ✅ Issue #3 → PR #4 (`Closes #3`) → merged → #3 auto-closed.

### End of Day 1: Reflect (10 min) — ✅ done
- [x] Ask Claude to summarize what you did and save useful preferences to **memory** (e.g. your preferred commit style). ✅ Saved `commit-style` and `py-interpreter` memories.

---

## DAY 2 — Power features + tie it together with a mini-project

### Block 7: CLAUDE.md & project memory (20 min) — ✅ done
- [x] Run `/init` to generate a `CLAUDE.md` documenting the repo. Read it — this is how Claude stays oriented in a project.
- [x] Learn the difference between `CLAUDE.md` (project facts) and the **memory** system (cross-session facts about you). ✅ Also learned `/memory` edits CLAUDE.md (set $EDITOR=code --wait); auto-memory store is separate.

### Block 8: Slash commands & skills (30 min)
Browse the real skills available, grouped by purpose:
- **Review / quality:** `/code-review`, `/security-review`, `/simplify`, `/verify`, `/run`
- **Project setup:** `/init`, `/review`
- **Config / automation:** `/update-config`, `/fewer-permission-prompts`, `/keybindings-help`
- **Research / reference:** `/deep-research`, `/claude-api`, `/loop`

Then try them:
- [x] Run `/code-review` on your working changes. ✅ Docs-only diff; verified CLAUDE.md claims, clean.
- [x] Try `/security-review` on a deliberately sketchy snippet (e.g. a hardcoded password) and see what it flags. ✅ Flagged eval RCE, 2× command injection, SQLi (High) + weak crypto (Medium); notably excluded hardcoded secrets by design.
- [x] Bonus: ran `/verify` — drove the todo.py CLI end-to-end with probes (runtime observation, vs `/code-review` which reads the diff).

### Block 9: Subagents (30 min) — ✅ done
- [x] Ask a research question that fans out, e.g. *"Explore best practices for structuring a Python CLI and report back."* — observe it delegating to an **Explore** or **Plan** agent. ✅ Ran TWO in parallel: a general-purpose agent (CLI best practices) + an Explore agent (todo.py structure → recommended keeping module-level functions, no class).
- [x] Note when delegation helps (broad search) vs. direct work (known file). ✅ Delegate broad/uncertain scope; do narrow/known work inline (e.g. a Grep).

### Block 10: Hooks & settings automation (40 min) — ✅ done
- [x] Use the `/update-config` skill or ask: *"Set up a hook that runs `python -m py_compile` after I edit any .py file."* ✅ Added a PostToolUse(Write|Edit) hook → `~/.claude/py-compile-hook.sh`; proved it fires by writing a syntax error and watching it get caught + fed back.
- [x] Learn that **automated "whenever X" behaviors live in hooks** (the harness runs them), not in memory.
- [x] Try `/fewer-permission-prompts` to auto-allowlist safe commands. ✅ Scanned transcripts; added 5 read-only GitHub MCP tools to project `.claude/settings.json`. Learned Claude Code already auto-allows common read-only commands, and interpreters/mutations must never be allowlisted.

### Block 11: Scheduled & looping tasks (20 min) — ✅ done
- [x] Use the `/loop` skill to run a prompt/command on a recurring interval (e.g. `/loop 10m /code-review`). Understand it's for *recurring, interval-based* tasks. ✅ Ran `/loop 1m /code-review`, watched it auto-fire, then cancelled via CronDelete. Session-scoped.
- [x] Ask in plain English for a scheduled/cron task (e.g. *"every weekday at 9am, summarize new commits"*) to see cron-style scheduling. ✅ Created an hourly cloud routine (`/schedule`) to snapshot the repo tree + commit. Learned: cloud routines have a 1-hour minimum, run in Anthropic's cloud, and need their OWN GitHub auth (separate from local gh/MCP) — the run hit `github_repo_access_denied` until cloud GitHub is authorized.

### Block 12: MCP servers (20 min) — ✅ done
- [x] Ask Claude *"What MCP tools do I have access to?"* and learn how MCP extends Claude to external systems (GitHub, Atlassian, Notion, M365, etc.). ✅ ~134 tools across ~20+ servers.
- [x] Note which integrations are actually connected in your setup — it varies by environment. ✅ Connected: GitHub (plugin), M365, Atlassian Rovo, Excalidraw, IDE. Many others available but need auth at claude.ai/customize/connectors. "Available" ≠ "connected".

### Block 13: Capstone mini-project (60–90 min) — ✅ done (built `notes.py`, a Markdown note organizer)
Tie it all together. Build a small but complete thing in this repo, e.g. a **CLI to-do app** or a **Markdown note organizer**:
1. [x] Ask Claude to **plan** it (plan mode). ✅ Real plan mode; clarified storage/commands/test framework, approved.
2. [x] Build it across a couple of files with tests. ✅ `notes.py` + `test_notes.py` (10 pytest tests) + `requirements-dev.txt`.
3. [x] `/code-review` and `/verify` (or `/run`) to confirm it works. ✅ 10/10 tests pass; `/verify` drove the CLI with probes; `/code-review` clean.
4. [x] Commit, push a branch, open a **PR**, run `/review`, then merge. ✅ PR #5 squash-merged (skipped redundant `/review` — diff identical to the passed `/code-review`).
5. [x] Ask Claude to update `CLAUDE.md` and save any lasting preferences to memory. ✅ CLAUDE.md updated (notes.py, Testing section, pytest dev dep); saved `prefers-pytest` memory.

### End of Day 2: Wrap-up (15 min) — ✅ done
- [x] Ask Claude for a written recap of every feature you touched and which to use when. ✅ Field-guide recap delivered.
- [x] Note 2–3 features you want to go deeper on next. ✅ Plan mode, hooks, parallel subagents.

---

## Verification / "did it work?" checks

You'll know the tour succeeded when, by end of Day 2, you have:
- [ ] **GitHub connection confirmed** (`get_me` or `! gh auth status`) and a remote configured — this is the Block 0 gate; if it's not green, GitHub steps won't run.
- [ ] A repo with real files, a generated `CLAUDE.md`, and commit history authored via Claude.
- [ ] At least one **PR opened and merged** through the GitHub integration, with an AI review run on it.
- [ ] One **hook** configured and observably firing after an edit.
- [ ] A working **capstone mini-project** that runs (`! python ...` or `/run`).
- [ ] A few **memory** entries capturing your preferences.

If any GitHub step fails, go back to Block 0: if *"Who am I on GitHub?"* errors, the MCP connection / `gh` auth / remote needs attention before the PR exercises.

---

## Notes / flexibility
- Times are rough; skip or linger as interest dictates. Breadth first — it's fine to only *recognize* a feature on day one and master it later.
- Everything here is reversible and sandboxed. Experiment freely; you can always `! git reset` or delete files.
- If a day runs short, the capstone (Block 13) is the best place to pull more hours into.
