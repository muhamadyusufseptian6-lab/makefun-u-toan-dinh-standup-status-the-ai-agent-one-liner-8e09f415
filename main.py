"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update an AI agent would give at the
daily standup: what it shipped, what it is working on, and what is
blocking it. Deterministic, stdlib-only, Python 3.13.
"""

import os
from pathlib import Path

ENTRY = (
    "Shipped the error tracker, tuning its alerts, blocked by error 9: "
    "it fixed the retry queue and got promoted to my manager."
)


def main() -> None:
    # Gate self-check: /output/entry.txt must be UTF-8 text of 1 to 160
    # characters, not only whitespace (kit gate, competition.yaml).
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    assert ENTRY.strip(), "entry is only whitespace"
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
