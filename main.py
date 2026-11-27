#!/usr/bin/env python3
"""Entry point: copy the poster this repository holds to /output/entry.png.

The poster itself is entry.png beside this file, drawn by generate.py
from the day's news. The grader runs this program with no network and
twice; both runs must write the same bytes, so this just copies the
file byte for byte. Outside the grader, MAKEFUN_OUTPUT_DIR stands in
for /output.
"""
import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.png"),
                os.path.join(out, "entry.png"))
