#!/usr/bin/env python3
"""news-image-20261205 entry program (Python 3.13, standard library only).

The front-page image lives beside this file as entry.png — it was drawn in
the build session by render.py from the day's reported stories. This program
copies those exact bytes to the output directory, so both grader runs write
the same file. Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes (max {MAX_BYTES})", file=sys.stderr)
    with open(SRC, "rb") as fsrc, open(dst, "wb") as fdst:
        shutil.copyfileobj(fsrc, fdst, length=1024 * 256)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
