"""The Dinner Table Argument Line.

A tiny deterministic entry for the make.fun bounty of the same name.
It writes one unpopular food opinion -- a single sharp sentence -- to
``entry.txt`` inside the output directory, and nothing else.
"""

import os
from pathlib import Path


LINE = "If it needs sauce to be edible, the cook failed, and the sauce is just an apology in a bottle."

MAX_CHARS = 180
MAX_WORDS = 25


def check_line(text: str) -> None:
    """Enforce the bounty gate before anything is written."""
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1-180 characters"
    assert len(text.split()) <= MAX_WORDS, "line must be at most 25 words"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text == text.strip(), "line must have no leading/trailing whitespace"


def main() -> Path:
    """Validate the line, then write it out exactly as-is.

    Returns the path written. ``write_text`` adds no newline, so the
    file holds exactly the line -- 94 characters, nothing more.
    """
    check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    main()
