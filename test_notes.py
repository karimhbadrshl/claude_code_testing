"""pytest tests for notes.py — the Markdown note organizer.

Run with:  py -m pytest test_notes.py -q
Core functions take a notes_dir argument, so tests use tmp_path for isolation
(no global NOTES_DIR state is touched).
"""

from datetime import datetime

import notes


def test_slugify_basic():
    assert notes.slugify("Buy milk") == "buy-milk"
    assert notes.slugify("Hello, World!!") == "hello-world"
    assert notes.slugify("  Spaced  Out  ") == "spaced-out"


def test_slugify_empty_falls_back():
    assert notes.slugify("!!!") == "note"
    assert notes.slugify("") == "note"


def test_add_note_creates_file(tmp_path):
    now = datetime(2026, 6, 29, 14, 30)
    path = notes.add_note(tmp_path, "Buy milk", "oat milk, 2%", now=now)
    assert path.exists()
    assert path.name == "20260629-1430-buy-milk.md"
    assert path.read_text(encoding="utf-8") == "# Buy milk\n\noat milk, 2%\n"


def test_add_note_same_minute_no_clobber(tmp_path):
    now = datetime(2026, 6, 29, 14, 30)
    p1 = notes.add_note(tmp_path, "Same", "first", now=now)
    p2 = notes.add_note(tmp_path, "Same", "second", now=now)
    assert p1 != p2
    assert p1.exists() and p2.exists()
    assert p1.read_text(encoding="utf-8").endswith("first\n")
    assert p2.read_text(encoding="utf-8").endswith("second\n")


def test_list_notes_empty(tmp_path):
    assert notes.list_notes(tmp_path) == []
    assert notes.list_notes(tmp_path / "does-not-exist") == []


def test_list_notes_chronological(tmp_path):
    notes.add_note(tmp_path, "Second", now=datetime(2026, 6, 29, 14, 32))
    notes.add_note(tmp_path, "First", now=datetime(2026, 6, 29, 14, 30))
    titles = [notes.note_title(p) for p in notes.list_notes(tmp_path)]
    assert titles == ["First", "Second"]


def test_search_notes_case_insensitive(tmp_path):
    notes.add_note(tmp_path, "Groceries", "Buy MILK and eggs", now=datetime(2026, 6, 29, 14, 30))
    notes.add_note(tmp_path, "Other", "unrelated", now=datetime(2026, 6, 29, 14, 31))
    results = notes.search_notes(tmp_path, "milk")
    assert len(results) == 1
    path, lines = results[0]
    assert notes.note_title(path) == "Groceries"
    assert any("MILK" in line for line in lines)


def test_search_notes_no_match(tmp_path):
    notes.add_note(tmp_path, "Note", "nothing here", now=datetime(2026, 6, 29, 14, 30))
    assert notes.search_notes(tmp_path, "absent") == []


def test_read_note_returns_content(tmp_path):
    notes.add_note(tmp_path, "Readme", "body text", now=datetime(2026, 6, 29, 14, 30))
    text = notes.read_note(tmp_path, 1)
    assert text == "# Readme\n\nbody text\n"


def test_read_note_bad_index(tmp_path):
    notes.add_note(tmp_path, "Only", now=datetime(2026, 6, 29, 14, 30))
    assert notes.read_note(tmp_path, 0) is None
    assert notes.read_note(tmp_path, 2) is None
    assert notes.read_note(tmp_path, -1) is None
