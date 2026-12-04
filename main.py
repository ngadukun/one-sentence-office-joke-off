"""One-sentence office joke entry for make.fun.

Prints the frozen entry text to stdout and writes the exact same bytes
to entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to output/ next to
this script), so the judge can compare entries by /output/entry.txt.
"""

import os
import sys
from pathlib import Path

ENTRY = "Our boss said the meeting could have been an email, so now we hold a weekly meeting about why the meeting could have been an email."


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent / "output"


def check_entry(text):
    # One sentence, under 200 characters, per the competition rules.
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    check_entry(ENTRY)
    data = ENTRY.encode("utf-8")
    sys.stdout.write(ENTRY + "\n")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
