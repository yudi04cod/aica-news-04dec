#!/usr/bin/env python3
"""Aica News 4 Dec — make.fun entry for news-image-20261204.

Copies the front-page image drawn for Friday 4 December 2026 to the
output directory. Standard library only; fully deterministic: the same
bytes are written on every run.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", OUT_DIR / "entry.png")


if __name__ == "__main__":
    main()
