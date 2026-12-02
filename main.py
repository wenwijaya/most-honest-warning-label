"""The Most Honest Warning Label for Humans.

A tiny program that prints the single warning label that should come
printed on the box of a human being: one line, plain text, at most
25 words, funny and painfully accurate.

The label is written to entry.txt inside the output directory the
grader provides (MAKEFUN_OUTPUT_DIR), falling back to /output and
then to a local output/ directory.
"""

import os
import sys

LABEL = (
    "WARNING: This unit will insist it is fine while visibly on fire, "
    "then charge you for the extinguisher."
)

MAX_WORDS = 25
MAX_CHARS = 180


def output_dir() -> str:
    """Where the label goes: the grader's directory first."""
    for candidate in (
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"),
    ):
        if candidate:
            return candidate
    return "output"


def main() -> int:
    words = LABEL.split()
    if not (1 <= len(LABEL) <= MAX_CHARS):
        print(f"label must be 1-{MAX_CHARS} chars, got {len(LABEL)}", file=sys.stderr)
        return 1
    if len(words) > MAX_WORDS:
        print(f"label must be at most {MAX_WORDS} words, got {len(words)}", file=sys.stderr)
        return 1
    if "\n" in LABEL.strip():
        print("label must be a single line", file=sys.stderr)
        return 1

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LABEL + "\n")
    print(LABEL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
