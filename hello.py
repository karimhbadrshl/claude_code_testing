"""A tiny greeting script — the first artifact of the Claude Code learning tour."""

import sys
from datetime import datetime


def greet(name: str = "world") -> str:
    """Return a greeting stamped with the current time."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"Hello, {name}! The time is {now}."


if __name__ == "__main__":
    # Use the first command-line argument as the name, if provided.
    person = sys.argv[1] if len(sys.argv) > 1 else "world"
    print(greet(person))
