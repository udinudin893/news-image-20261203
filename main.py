#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

Pure standard library: the image is committed in this repository as
entry.png (rendered at build time by render.py) and is simply copied to
the output directory. No Pillow, no fonts, no rendering and no network
at run time, so the stock grading image reproduces it byte-for-byte.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
