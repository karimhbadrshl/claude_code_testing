"""A tiny plain-text CLI to-do app — built during the Claude Code learning tour.

Usage:
    py todo.py add "Buy milk"
    py todo.py list
    py todo.py done 1

Tasks are stored one per line in todos.txt, formatted as "[ ] text" or "[x] text".
"""

import argparse
import os

TODO_FILE = "todos.txt"


def load() -> list[str]:
    """Return the saved tasks (one per line). Empty list if the file is missing."""
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f if line.strip()]


def save(tasks: list[str]) -> None:
    """Write tasks back to disk, one per line."""
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(tasks) + ("\n" if tasks else ""))


def cmd_add(text: str) -> None:
    tasks = load()
    tasks.append(f"[ ] {text}")
    save(tasks)
    print(f"Added: {text}")


def cmd_list() -> None:
    tasks = load()
    if not tasks:
        print("No tasks yet. Add one with:  py todo.py add \"your task\"")
        return
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")


def cmd_done(n: int) -> None:
    tasks = load()
    if n < 1 or n > len(tasks):
        print(f"No task #{n}. There are {len(tasks)} task(s).")
        return
    if tasks[n - 1].startswith("[x]"):
        print(f"Task #{n} was already done.")
        return
    tasks[n - 1] = tasks[n - 1].replace("[ ]", "[x]", 1)
    save(tasks)
    print(f"Marked task #{n} done.")


def main() -> None:
    parser = argparse.ArgumentParser(description="A tiny plain-text to-do app.")
    sub = parser.add_subparsers(dest="command")

    add_p = sub.add_parser("add", help="add a new task")
    add_p.add_argument("text", help="the task text")

    sub.add_parser("list", help="list all tasks")

    done_p = sub.add_parser("done", help="mark a task done by its number")
    done_p.add_argument("number", type=int, help="the task number from `list`")

    args = parser.parse_args()

    if args.command == "add":
        cmd_add(args.text)
    elif args.command == "list":
        cmd_list()
    elif args.command == "done":
        cmd_done(args.number)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
