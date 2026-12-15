#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single funny late-excuse line (UTF-8, 1-200 characters)
to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "My alarm clock filed for divorce and kept the snooze button, "
    "so I woke up single, shoeless, and twenty minutes late."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
