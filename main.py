"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single one-line excuse (at most 160 characters) as UTF-8 text
to /output/entry.txt. Pure standard library, no network, no input.
If /output cannot be created or written (e.g. a local checkout without
permission), the line is printed to stdout instead so the entry can
still be inspected.
"""

import os
import sys

LINE = (
    "I arrived 20 minutes early, rewarded myself with a five-minute "
    "car nap, and woke up at 9:40 as a cautionary tale."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local fallback: /output is not writable on this machine.
        sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
