#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins.

Writes one loading-screen tip (a single sentence, at most 25
words, within the 1-160 character UTF-8 gate) to
/output/entry.txt. Deterministic: the same tip on every run.

Candidates weighed against the judge criteria (small familiar
adult indignity, one clean turn, second-person fake
helpfulness, quotable, short):
- the empty milk carton returned to the fridge as a breakfast
  jump scare: specific and quotable, but longer;
- watering a plant, because guilt is not a nutrient: clean,
  but the scene is thinner;
- checking for toilet paper before sitting: the most
  universally felt small humiliation, with the sharpest
  one-word turn and the shortest text, which also helps the
  smaller-text tie-break.

The program checks the tip against the competition gates
first: UTF-8 text, 1-160 characters, at most 25 words, one
sentence, one line, no control characters.
"""

import os
import sys

ENTRY = (
    "Tip: Check for toilet paper before you sit; "
    "optimism is not absorbent."
)


def main() -> None:
    text = ENTRY
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 160:
        print(
            f"gate failure: entry is {len(text)} characters, "
            "must be 1-160",
            file=sys.stderr,
        )
        sys.exit(1)
    if len(text.split()) > 25:
        print(
            f"gate failure: entry is {len(text.split())} words, "
            "must be at most 25",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)
    # One-sentence gate: exactly one sentence-ending mark, at the end,
    # with real words before it and no doubled spaces inside.
    terminators = [ch for ch in text if ch in ".!?"]
    if len(terminators) != 1 or text[-1] not in ".!?":
        print(
            "gate failure: entry must be exactly one sentence "
            "ending in ., !, or ?",
            file=sys.stderr,
        )
        sys.exit(1)
    if len(text[:-1].split()) < 3 or "  " in text:
        print(
            "gate failure: entry needs at least three words "
            "and single spaces",
            file=sys.stderr,
        )
        sys.exit(1)
    text.encode("utf-8")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and verify: the file must hold exactly the tip.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry mismatch after write"
    assert len(written) == len(text)
    print(
        f"Wrote {len(text)} characters, {len(text.split())} words "
        f"to {path}"
    )


if __name__ == "__main__":
    main()
