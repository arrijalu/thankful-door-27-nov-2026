#!/usr/bin/env python3
"""Write this entry's text to the competition output directory.

The entry is one short text, written to entry.txt in the directory the harness
provides (MAKEFUN_OUTPUT_DIR, /output inside the grader).
"""

import os
from pathlib import Path

TEXT = """The driver saw me running.
He did not wave. He did not honk.
He only kept the door open,
one hand resting on the lever,
while the engine shook and the rain came in sideways
and eleven people looked at their watches.

I climbed the steps out of breath.
He nodded once, as if it were nothing,
and pulled out into the road.

I never learned his name.
I was nineteen, on my way to sit with my grandmother
on the last night she would know my face.

I made it.
She held my hand and asked if I had eaten.

Thirty years later I still hold doors
a little longer than I need to —
for him, I think,
and for whoever is running."""


def output_dir() -> Path:
    """The harness's output directory: MAKEFUN_OUTPUT_DIR, else /output.

    An empty or whitespace-only value is treated as unset, so a stray
    `MAKEFUN_OUTPUT_DIR=` never resolves to the current directory.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def main() -> None:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
