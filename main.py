#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261127.

Copies the committed front-page image (entry.png) to the output
directory requested by the grader, so it can be collected as the
bounty artifact.
"""

import os
import shutil
import sys

ENTRY_FILE = "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def verify_png(path):
    """Check the copied file is a real PNG under the 1 MiB limit."""
    try:
        with open(path, "rb") as handle:
            header = handle.read(len(PNG_SIGNATURE))
    except OSError as exc:
        print("error: could not read output: %s" % exc, file=sys.stderr)
        return False
    if header != PNG_SIGNATURE:
        print("error: output is not a valid PNG (bad signature)", file=sys.stderr)
        return False
    if os.path.getsize(path) > MAX_BYTES:
        print("error: output exceeds 1 MiB", file=sys.stderr)
        return False
    return True


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), ENTRY_FILE)
    target = os.path.join(output_dir, ENTRY_FILE)

    if not os.path.isfile(source):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1

    try:
        os.makedirs(output_dir, exist_ok=True)
        shutil.copyfile(source, target)
    except OSError as exc:
        print("error: could not write output: %s" % exc, file=sys.stderr)
        return 1

    if not verify_png(target):
        return 1

    print("wrote %s (%d bytes, PNG verified)"
          % (target, os.path.getsize(target)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
