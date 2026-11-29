#!/usr/bin/env python3
"""One Day in the World - Saturday 28 November 2026.

A tiny entry program for the make.fun news-image-20261128 bounty. The
poster itself was drawn once, at build time, with PIL and the DejaVu
system fonts (see render.py), and stored next to this script as
entry.png. All this program does is copy that finished image into the
directory named by MAKEFUN_OUTPUT_DIR (default /output), creating the
directory if needed. It never writes inside the repository directory,
needs no network, and uses only the Python standard library.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        raise SystemExit("entry.png is missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    if os.path.abspath(dest) == os.path.abspath(SOURCE):
        return  # output already is the bundled image; nothing to copy
    shutil.copyfile(SOURCE, dest)


if __name__ == "__main__":
    main()
