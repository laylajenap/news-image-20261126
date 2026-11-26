#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

Standard library only: the image (entry.png, drawn in code by draw.py in
this same repository) sits beside this file, and this program copies it to
the output directory. Paths resolve from this file's own location, never
from the working directory, so the program works from any cwd.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(dst, 0o644)
    try:
        os.chmod(outdir, 0o755)
    except OSError:
        pass


if __name__ == "__main__":
    main()
