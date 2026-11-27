#!/usr/bin/env python3
"""news-image-20261127 entry: copy the built image to /output/entry.png.

The image (entry.png beside this file) sums up Friday 27 November 2026's
world news in four panels: the US Thanksgiving storm, New Zealand's election
result, Russian strikes on Ukraine, and Argentina's central-bank money
printing ban. The program runs with no network and only copies the file.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"

DST.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, DST)
print(f"wrote {DST} ({DST.stat().st_size} bytes)")
