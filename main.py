#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one short, witty excuse for being late to work to
/output/entry.txt (1-140 characters, UTF-8). Deterministic:
the same line on every run, no input, no network.
"""

import os

LINE = "Sorry I'm late \u2014 my neighbour's parrot learned my alarm sound and kept hitting snooze."


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback when /output is not writable (grader always has it).
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
