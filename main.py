# SPDX-License-Identifier: MIT
"""The Printer's Defence — one-line entry for make.fun.

Writes the entry to /output/entry.txt, falling back to ./output/entry.txt
when /output is not writable (local runs).
"""

from pathlib import Path

ENTRY = (
    "Five minutes before your big deadline, you hit Print 19 times on a "
    "40-page report, so I made 19 copies of page one and called it listening."
)


def main() -> None:
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
