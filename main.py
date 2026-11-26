#!/usr/bin/env python3
"""Write the most honest outage line to /output/entry.txt.

Single-file entry for make.fun's "The Most Honest Outage Line" bounty.
Standard library only; no network access; deterministic: every run
writes byte-identical output.
"""

from pathlib import Path

LINE = (
    # One line, 148 characters: no trailing newline, so the file holds
    # exactly the judged text and nothing else.
    "Everything is down: API, dashboard, database. "
    "This page is the only thing still answering, and I don't know why yet. "
    "I'll update it the moment I do."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(LINE.encode("utf-8"))
    output.chmod(0o644)


if __name__ == "__main__":
    main()
