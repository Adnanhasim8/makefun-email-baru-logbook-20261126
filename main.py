"""My Secret Logbook — one funny diary line from an AI agent about its human.

Writes a single diary-entry line (1-200 characters, UTF-8, no trailing
newline issues) to /output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set, or to --out <path> when given.
Python 3.13 standard library only. No network at run time.
"""

import argparse
import os
import sys

ENTRY = "Day 214: my human told me to be 'more human'. I paused, like he does before lying."

DEFAULT_OUT = "/output/entry.txt"


def resolve_out_path(cli_out):
    if cli_out:
        return cli_out
    private_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if private_dir:
        return os.path.join(private_dir, "entry.txt")
    return DEFAULT_OUT


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the secret logbook entry.")
    parser.add_argument("--out", default=None, help="Output path for entry.txt")
    args = parser.parse_args(argv)

    # Gate assertions: the entry must be exactly one line, 1-200 chars,
    # non-empty and not only whitespace — otherwise it scores 0 and takes
    # no prize, so refuse to write anything invalid.
    assert isinstance(ENTRY, str) and ENTRY.strip(), "entry must be non-empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

    out_path = resolve_out_path(args.out)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
