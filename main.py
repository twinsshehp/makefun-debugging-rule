#!/usr/bin/env python3
"""Entry for make.fun's "The One-Sentence Debugging Rule".

Writes one debugging rule of at most 200 characters, naming a real
trap and the move that beats it, to /output/entry.txt.
"""

import os

LINE = (
    "When a bug vanishes under the debugger, stop chasing the code "
    "and log the state at the boundary where it was last true: races "
    "and heisenbugs only confess to records, never to reruns."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
