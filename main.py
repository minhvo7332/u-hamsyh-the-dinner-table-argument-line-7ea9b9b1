#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry (program/v1).

Writes one single-sentence unpopular food opinion to /output/entry.txt.
The line is the product; the program is deliberately trivial so the
graded artifact is exactly the text below, byte for byte.
"""

import os
import sys

LINE = "If it needs sauce to be edible, the cook failed, and the sauce is just an apology in a bottle."


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
    # not only white space; one sentence, one line, <= 25 words.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars"
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words"
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
