#!/usr/bin/env python3
"""Entry for 'The Worst Excuse for Replying k to a Three-Paragraph Message'.

Variant 2: a rush-hour bus, a hard brake, and a thumb that only managed
to send the letter k. Writes a single one-line excuse to entry.txt in
the output directory. Pure standard library, deterministic, no network.
"""

import os

ENTRY = (
    "You wrote three paragraphs and I read every word twice on the "
    "packed bus, then the driver braked, my thumb slipped, and the only "
    "letter that survived was k. The woman next to me saw it happen. I "
    "spent the next four stops staring at it, too scared to send a "
    "single word after it."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
