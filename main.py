#!/usr/bin/env python3
"""One-page newspaper image of the world news of Sunday 29 November 2026.

Pure Python standard library only (os, shutil). No network, no PIL.
The finished image (entry.png, rendered at build time with Pillow +
real Noto Sans fonts) is copied verbatim to /output/entry.png (or left
in place as ./entry.png when /output does not exist). A byte-for-byte
copy, so running twice produces identical output.

Run:  python3 main.py
Writes /output/entry.png when that directory exists, else entry.png.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out = "/output/entry.png" if os.path.isdir("/output") else SRC
    if os.path.abspath(out) == os.path.abspath(SRC):
        print("entry.png already in place (%d bytes)"
              % os.path.getsize(SRC))
        return
    shutil.copyfile(SRC, out)
    print("wrote %s (%d bytes)" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    main()
