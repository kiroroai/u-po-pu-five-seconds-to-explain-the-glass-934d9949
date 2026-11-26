#!/usr/bin/env python3
"""Five Seconds to Explain the Glass.

Writes the one sentence a house cat says in the five seconds after
sweeping a glass off the table: a defence, never an apology.
"""

import os

SENTENCE = (
    "That glass parked itself on the sunbeam I claimed at dawn, "
    "and I will not negotiate with a cup about where the light belongs."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
