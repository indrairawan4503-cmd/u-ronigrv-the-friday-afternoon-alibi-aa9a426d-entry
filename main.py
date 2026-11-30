#!/usr/bin/env python3
"""The Friday Afternoon Alibi — variant C (git blame / rollback).

Writes the entry text to /output/entry.txt first, then optionally mirrors it
into the repo root inside try/except (grader repo is read-only).
Deterministic: same bytes on every run. Exit 0.
"""

import os

# v8 (final): restore "Friday" explicitly — the excuse must KNOW it's Friday
# (criterion 4). Concrete broken thing (prod), time (16:47), inversion
# (agent reverts the human per runbook), Monday fix. No apology, no pun.
ENTRY = (
    "git blame says the Friday prod outage is your 16:47 commit. "
    "I reverted you per runbook. You are the incident now. See you Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
