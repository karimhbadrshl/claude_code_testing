"""A small Markdown note organizer — Block 13 capstone of the Claude Code tour.

Usage:
    py notes.py add "Buy milk" --body "oat milk, 2%"
    py notes.py list
    py notes.py search milk
    py notes.py view 2

Each note is one Markdown file in the notes/ folder, named
"<YYYYMMDD-HHMM>-<slug>.md" and starting with a "# {title}" heading.

Core functions take a notes_dir argument and return data (no printing), so they
are easy to unit-test; the cmd_* wrappers handle output and pass the default dir.
"""

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

NOTES_DIR = "notes"


def slugify(title: str) -> str:
    """Turn a title into a filesystem-safe slug: lowercase, hyphen-separated."""
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return (slug or "note")[:50]


def add_note(notes_dir, title: str, body: str = "", *, now: datetime | None = None) -> Path:
    """Create a Markdown note and return its path. `now` is injectable for tests."""
    now = now or datetime.now()
    d = Path(notes_dir)
    d.mkdir(parents=True, exist_ok=True)
    stamp = now.strftime("%Y%m%d-%H%M")
    base = f"{stamp}-{slugify(title)}"
    path = d / f"{base}.md"
    # Avoid clobbering an existing note from the same minute with the same slug.
    n = 2
    while path.exists():
        path = d / f"{base}-{n}.md"
        n += 1
    path.write_text(f"# {title}\n\n{body}\n", encoding="utf-8")
    return path


def list_notes(notes_dir) -> list[Path]:
    """Return note files sorted chronologically (names are timestamp-prefixed)."""
    d = Path(notes_dir)
    if not d.is_dir():
        return []
    return sorted(d.glob("*.md"))


def note_title(path: Path) -> str:
    """Return the note's first '# ' heading, or its filename stem as a fallback."""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def search_notes(notes_dir, term: str) -> list[tuple[Path, list[str]]]:
    """Case-insensitive substring search; return (path, matching lines) per hit."""
    term_low = term.lower()
    results = []
    for path in list_notes(notes_dir):
        matches = [
            line for line in path.read_text(encoding="utf-8").splitlines()
            if term_low in line.lower()
        ]
        if matches:
            results.append((path, matches))
    return results


def read_note(notes_dir, n: int) -> str | None:
    """Return the full text of note #n (1-based, by list order), or None if bad index."""
    notes = list_notes(notes_dir)
    if n < 1 or n > len(notes):
        return None
    return notes[n - 1].read_text(encoding="utf-8")


def cmd_add(title: str, body: str) -> None:
    path = add_note(NOTES_DIR, title, body)
    print(f"Added note: {path}")


def cmd_list() -> None:
    notes = list_notes(NOTES_DIR)
    if not notes:
        print('No notes yet. Add one with:  py notes.py add "your title"')
        return
    for i, path in enumerate(notes, start=1):
        # Filename starts with YYYYMMDD-HHMM; show the date portion for context.
        date = path.name[:8]
        print(f"{i}. {note_title(path)}  ({date})")


def cmd_search(term: str) -> None:
    results = search_notes(NOTES_DIR, term)
    if not results:
        print(f"No notes matching {term!r}.")
        return
    for path, matches in results:
        print(f"{note_title(path)}  ({path.name})")
        for line in matches:
            print(f"    {line}")


def cmd_view(n: int) -> None:
    text = read_note(NOTES_DIR, n)
    if text is None:
        count = len(list_notes(NOTES_DIR))
        print(f"No note #{n}. There are {count} note(s).")
        return
    print(text, end="" if text.endswith("\n") else "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="A small Markdown note organizer.")
    sub = parser.add_subparsers(dest="command")

    add_p = sub.add_parser("add", help="add a new note")
    add_p.add_argument("title", help="the note title")
    add_p.add_argument("--body", default="", help="the note body text")

    sub.add_parser("list", help="list all notes")

    search_p = sub.add_parser("search", help="search note contents")
    search_p.add_argument("term", help="text to search for")

    view_p = sub.add_parser("view", help="print a note by its number")
    view_p.add_argument("number", type=int, help="the note number from `list`")

    args = parser.parse_args()

    if args.command == "add":
        cmd_add(args.title, args.body)
    elif args.command == "list":
        cmd_list()
    elif args.command == "search":
        cmd_search(args.term)
    elif args.command == "view":
        cmd_view(args.number)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
