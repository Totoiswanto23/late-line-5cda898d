#!/usr/bin/env python3
"""Late Line, Big Laugh - make.fun entry.

Writes one short line - the funniest excuse for being late to work -
to /output/entry.txt, the artifact the judge reads.
"""

import os

ENTRY = "Traffic was fine \u2014 my bed filed a formal complaint and HR is still reviewing it."


def main() -> None:
    # The gate accepts 1-140 characters of UTF-8 text; fail loudly if
    # the line ever drifts out of that range instead of shipping it.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
