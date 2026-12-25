#!/usr/bin/env python3
"""Fast run-length decoder: a3b2c1 -> aaabbc.

Works on raw bytes with a single regex pass, so there is no text
decoding overhead and multi-digit counts (a12) expand correctly. A symbol with
no count after it stands for a single copy.

Input/output modes:
  - stdin -> stdout (the usual pipe setup)
  - `main.py IN OUT` decodes one file into another
  - with empty stdin, every /input/*.in is decoded to /output/<name>.out
"""
import os
import re
import sys
from glob import glob

RUN = re.compile(rb"([^\s\d])(\d+)")


def decode(data: bytes) -> bytes:
    return RUN.sub(lambda m: m.group(1) * int(m.group(2)), data)


def main() -> int:
    args = sys.argv[1:]
    if len(args) >= 2:
        with open(args[0], "rb") as fh:
            payload = fh.read()
        with open(args[1], "wb") as fh:
            fh.write(decode(payload))
        return 0
    if len(args) == 1:
        with open(args[0], "rb") as fh:
            sys.stdout.buffer.write(decode(fh.read()))
        return 0

    data = sys.stdin.buffer.read()
    if data:
        sys.stdout.buffer.write(decode(data))
        return 0

    inputs = sorted(glob("/input/*.in"))
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for path in inputs:
            stem = os.path.splitext(os.path.basename(path))[0]
            with open(path, "rb") as fh:
                payload = fh.read()
            with open(os.path.join("/output", stem + ".out"), "wb") as fh:
                fh.write(decode(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
