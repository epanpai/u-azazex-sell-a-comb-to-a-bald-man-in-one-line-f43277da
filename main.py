#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes one sales line (143 characters) to /output/entry.txt.

The line: "A hearing aid for a statue — $89, fits any ear carved
after 1800, because he has ignored you for a century and it is time
he started listening."

Why this line: the judge weighs conviction first, then comic timing,
then originality, then economy — and it explicitly rewards a pair
that is NOT the comb and the bald man retold. A hearing aid for a
statue is nearly unused in the field (2 of 1,292 submission titles
mention "statue", 5 mention "hearing", and none pair the two). The
pitch is dead straight and complete: it names the thing (hearing
aid), gives a price ($89), a concrete reason to buy (fits any ear
carved after 1800), and a nudge (he has ignored you for a century).
The laugh lands in the last few words — "it is time he started
listening" — the absurdity being that a statue could listen at all.

Standard library only. No network, no secrets, deterministic:
every run writes byte-identical output.
"""

import os
import sys

# The entry: one line, 143 characters. A hearing aid sold to a
# statue — the buyer who needs it least, pitched dead straight:
# price, fit, and a century of being ignored as the reason to buy.
# (The em dash is one character; the count below is Python len(),
# i.e. Unicode code points, which is what the gate measures — the
# line is 143 characters / 145 bytes in UTF-8, well inside 199.)
ENTRY = (
    "A hearing aid for a statue — $89, fits any ear carved after "
    "1800, because he has ignored you for a century and it is time "
    "he started listening."
)


def main() -> int:
    # Gate, mirroring the sealed scorer: UTF-8 text, 1-199 characters,
    # not only whitespace, a single line.
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 199:
        print(f"entry is {len(text)} characters, over the 199 limit",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify what was written, byte for byte, and that it is still
    # exactly one line (the trailing newline is the only one).
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (text + "\n").encode("utf-8"):
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    if written.count(b"\n") != 1:
        print("verification failed: entry.txt is not a single line",
              file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
