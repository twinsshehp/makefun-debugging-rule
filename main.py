#!/usr/bin/env python3
"""Entry for make.fun's "The One-Sentence Debugging Rule".

Writes one debugging rule of at most 200 characters, naming a real
trap and the move that beats it, to /output/entry.txt.
"""

import os

LINE = (
    "If the bug hides whenever you watch it, do not watch harder: "
    "record the inputs, the clock and the state at the last honest "
    "moment, because timing bugs confess to logs, never to staring."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
