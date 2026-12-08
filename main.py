#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

One vivid sentence (120 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into
a restaurant-grade bowl. Writes the sentence to /output/entry.txt.

Python 3.13, standard library only. No network, no randomness,
no clock, no environment dependence: the output is a constant,
so two runs are byte-identical by construction.
"""

import os
import sys

ENTRY = "A spoon of black garlic oil turns the broth smoky, bitter and dark as soy \u2014 a ramen-shop bowl where a packet used to be."

GATE_MIN = 1
GATE_MAX = 180


def main() -> int:
    text = ENTRY
    # Gate self-check: UTF-8, 1-180 characters, not only whitespace,
    # a single sentence, no surrounding whitespace.
    assert isinstance(text, str)
    assert GATE_MIN <= len(text) <= GATE_MAX, f"length {len(text)} outside 1-180"
    assert text.strip() == text, "surrounding whitespace"
    assert text.count(".") == 1, "must be a single sentence"
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back what was written and confirm it is exactly the gated
    # text: a partial or recoded write in the sandbox must fail loudly
    # here instead of silently reaching the judge.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the gated text"
    assert len(written.encode("utf-8")) == len(text.encode("utf-8"))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
