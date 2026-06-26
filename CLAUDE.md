# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A sandbox for learning Claude Code (see `README.md`: "Testing Claude Code with GitHub"). It contains small, self-contained Python scripts created while working through `LEARNING_PLAN.md`, a 2-day feature tour. There is no application framework, build system, or dependency manifest — everything is standard-library Python 3, run directly.

## Running the code

This machine invokes Python as `py`, **not** `python` (the bare `python` command is not on PATH):

```
py hello.py [name]          # timestamped greeting; optional name argument
py todo.py add "task text"  # append a task
py todo.py list             # list tasks, numbered
py todo.py done <n>         # mark task #n complete
```

There are no tests, linters, or build steps configured. If adding tests, none are present to mirror — `pytest` over stdlib `unittest` is a reasonable default, but confirm before introducing dependencies (the repo is currently dependency-free).

## Scripts

- **`hello.py`** — single `greet(name)` function returning a time-stamped greeting; reads an optional name from `sys.argv`.
- **`todo.py`** — a plain-text to-do CLI using `argparse` subcommands (`add`/`list`/`done`). State lives in `todos.txt` at the working directory, one task per line formatted `[ ] text` / `[x] text`. `load()`/`save()` wrap the file I/O; each subcommand has a `cmd_*` handler. `todos.txt` is runtime data and is gitignored — never commit it.

## Conventions

- Keep scripts dependency-free and runnable directly with `py`, matching the existing style (module docstring with a usage example, type hints, small focused functions).
- Git: work on a feature branch off `main` (not direct commits to `main`), open a PR, and use squash merges — this is how the existing history (`#2`, `#4`) was built. Link fixes to issues with `Closes #<n>` in the PR body.
