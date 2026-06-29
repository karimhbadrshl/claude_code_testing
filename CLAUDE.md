# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A sandbox for learning Claude Code (see `README.md`: "Testing Claude Code with GitHub"). It contains small, self-contained Python scripts created while working through `LEARNING_PLAN.md`, a 2-day feature tour. There is no application framework, build system, or dependency manifest — everything is standard-library Python 3, run directly.

## Running the code

This machine invokes Python as `py`, **not** `python` (the bare `python` command is not on PATH):

```
py hello.py [name]            # timestamped greeting; optional name argument
py todo.py add "task text"    # append a task
py todo.py list               # list tasks, numbered
py todo.py done <n>           # mark task #n complete
py notes.py add "title" --body "text"   # create a Markdown note
py notes.py list              # list notes, numbered
py notes.py search <term>     # search note contents
py notes.py view <n>          # print note #n
```

## Testing

Tests use **`pytest`** (the only third-party dependency, and dev-only — the runtime scripts stay stdlib-only). Install user-scope (no admin rights on this machine) and run:

```
py -m pip install --user -r requirements-dev.txt
py -m pytest -q                 # all tests
py -m pytest test_notes.py -q   # one file
```

`test_notes.py` is the pattern to mirror: import the module, call its core functions (which take a directory argument), and isolate filesystem state with pytest's `tmp_path`. Only `notes.py` has tests so far; `hello.py`/`todo.py` do not.

## Scripts

- **`hello.py`** — single `greet(name)` function returning a time-stamped greeting; reads an optional name from `sys.argv`.
- **`todo.py`** — a plain-text to-do CLI using `argparse` subcommands (`add`/`list`/`done`). State lives in `todos.txt` at the working directory, one task per line formatted `[ ] text` / `[x] text`. `load()`/`save()` wrap the file I/O; each subcommand has a `cmd_*` handler. `todos.txt` is runtime data and is gitignored — never commit it.
- **`notes.py`** — a Markdown note organizer (`argparse` subcommands `add`/`list`/`search`/`view`). Each note is one file in the `notes/` folder, named `<YYYYMMDD-HHMM>-<slug>.md`, starting with a `# title`. **Core logic is separated from I/O for testability**: functions (`add_note`, `list_notes`, `search_notes`, `read_note`, `slugify`) take a `notes_dir` argument and return data; thin `cmd_*` wrappers do the printing. `notes/` is runtime data and is gitignored — never commit it.

## Conventions

- Keep the **runtime scripts** dependency-free and runnable directly with `py`, matching the existing style (module docstring with a usage example, type hints, small focused functions). `pytest` is allowed but only as a dev dependency for tests — confirm before adding any further dependency.
- For anything testable, separate core logic from I/O (functions take inputs and return data; `cmd_*`/CLI wrappers do the printing), as in `notes.py` — it makes unit tests straightforward.
- Git: work on a feature branch off `main` (not direct commits to `main`), open a PR, and use squash merges — this is how the existing history (`#2`, `#4`, `#5`) was built. Link fixes to issues with `Closes #<n>` in the PR body.
