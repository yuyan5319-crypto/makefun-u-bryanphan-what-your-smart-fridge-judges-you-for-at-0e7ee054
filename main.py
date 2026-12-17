#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes one family-friendly sentence: the group-chat message a smart
fridge sends after the fourth 2 AM door opening. The joke turns on
expiry dates -- everything in the fridge is still good, dignity isn't.
"""

import os
import re

LINE = (
    "Fourth 2 AM opening and they're still just staring into my cold "
    "glow — the milk hasn't expired, but their dignity is past its date."
)


def check(line: str) -> None:
    """Gate self-check: 1-180 chars, non-blank, exactly one sentence.

    Sentence ends are counted with a regex that requires whitespace or
    end-of-text after the punctuation, so dots inside domains or
    abbreviations never inflate the count.
    """
    assert 1 <= len(line) <= 180, f"length {len(line)} outside 1..180"
    assert line.strip(), "line is only whitespace"
    ends = re.findall(r"[.!?](?:\s|$)", line)
    assert len(ends) == 1, f"expected one sentence, found {len(ends)} ends"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read back and re-verify what the scorer will see.
    with open(path, encoding="utf-8") as fh:
        check(fh.read())


if __name__ == "__main__":
    main()
