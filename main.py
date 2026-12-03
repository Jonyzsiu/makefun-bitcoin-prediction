#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow - make.fun entry (program/v1).

Writes one short Bitcoin price forecast for the close of December 6
(the day after entries close) to /output/entry.txt, the artifact the
house gate scores: UTF-8 text, 1-280 characters, not only whitespace.
The price is a fixed number written into the program, with a sentence
of reasoning; nothing is fetched and nothing is random, so both graded
runs produce byte-identical output.
"""

import os

TEXT = "Bitcoin closes December 6 at $91,750: buyers keep defending the $90,000 level while ETF inflows stay steady, so the range holds and grinds a touch higher. Wrong if the daily close breaks below $88,000, which would open a fast slide toward $84,000."


def main():
    # Guard: enforce the house gate before writing anything, so a bad
    # forecast fails loudly here instead of scoring 0 in the sandbox.
    text = TEXT
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"text is {len(text)} chars, gate needs 1-280")
    if not text.strip():
        raise SystemExit("text is only whitespace, gate needs real text")
    if "$91,750" not in text:
        raise SystemExit("forecast must name its price")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
