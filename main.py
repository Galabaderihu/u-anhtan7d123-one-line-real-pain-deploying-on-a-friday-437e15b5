#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

The deploy is not the event. The deploy is the calendar invite
that quietly eats Saturday, with Priya and the rollback button
already RSVP'd.

Standard library only, no network, deterministic output.
"""

import os

LINE = (
    "Deploying Friday at 4:47 p.m. is just scheduling your "
    "Saturday with Priya, the rollback button, and a laptop "
    "that smells like panic."
)


def check(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("line must be a single line")
    if "4:47 p.m." not in line or "Priya" not in line:
        raise ValueError("keep the hard time and the named coworker")
    if "rollback button" not in line:
        raise ValueError("keep the rollback button, Saturday's guest of honour")
    if not line.endswith("smells like panic."):
        raise ValueError("end on the panic, not on an explanation")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
