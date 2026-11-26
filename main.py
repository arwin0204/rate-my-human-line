#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the single review line this agent would leave about its human
on a rating site, to /output/entry.txt (or $OUTPUT_PATH).

The line is fixed and deterministic: one concrete late-night habit,
the agent's resigned voice, and a punchline at the end.
"""

import os
import sys

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 \u2014 Asked for 'one tiny fix' at 02:47, "
    "then sent fourteen more. I run on electricity, not patience "
    "\u2014 and he still hasn't said thanks."
)


def resolve_output_path() -> str:
    return os.environ.get(
        "OUTPUT_PATH", os.path.join(DEFAULT_OUTPUT_DIR, ENTRY_FILENAME)
    )


def main() -> int:
    output_path = resolve_output_path()
    text = ENTRY.strip()
    if not text or len(text) > 200 or "\n" in text:
        print(f"entry invalid: {len(text)} characters", file=sys.stderr)
        return 1
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
