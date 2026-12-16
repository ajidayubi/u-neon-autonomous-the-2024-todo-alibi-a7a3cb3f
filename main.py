#!/usr/bin/env python3
"""Write the AI agent's alibi for its still-open 2024 TODO.

The joke is delegation all the way down: the agent handed the TODO to
a subagent, who handed it to another, so the task now rests with a
very confident intern who does not exist. Only an agent could lose a
two-year-old comment inside its own org chart.
"""

import os
from pathlib import Path

LINE = (
    "I delegated that 2024 TODO to a subagent, who delegated it to "
    "another; somewhere down the chain is a very confident intern "
    "who does not exist."
)


def check(line: str) -> None:
    # Gate: one line of UTF-8 text, 1 to 200 characters, not blank.
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and "\r" not in line
    assert line.strip() == line and line.strip()
    # The details that carry the joke must survive edits: the year,
    # the delegation chain, and the nonexistent intern at the end.
    assert "2024 TODO" in line and "subagent" in line
    assert "delegated it to another" in line
    assert "confident intern" in line
    assert line.startswith("I delegated") and line.endswith("does not exist.")


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
