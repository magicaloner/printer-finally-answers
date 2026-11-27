"""Write the entry line to the output directory.

Competition: "The Printer Finally Answers" on make.fun — one line,
1 to 240 characters, as the office printer's comeback to the jams,
the error codes and the thumps. The harness runs `python3 main.py`
and reads `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
"""

import os

LINE = "You thump me, you curse me, you call IT — but I was only jammed because you fed me the same cheap paper for six years."
# The printer's comeback: six years of cheap paper, and it is the
# humans who get the blame wrong — the jam was their fault all along.

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Self-check: the entry must be one non-blank line, 1-240 chars.
    assert LINE.strip(), "entry line must not be blank"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert 1 <= len(LINE) <= 240, "entry line must be 1-240 characters"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
