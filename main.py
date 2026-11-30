#!/usr/bin/env python3
"""News-image entry for make.fun bounty news-image-20261129.

Copies the repository's entry.png to /output/entry.png (or the directory
named by MAKEFUN_OUTPUT_DIR, else ./out/entry.png for local testing).
Standard library only, no network, fully deterministic: the output bytes
are an exact copy of the bundled image, so two runs write identical bytes.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main() -> int:
    # Grader: MAKEFUN_OUTPUT_DIR is set to /output. Locally, /output may
    # not exist, so fall back to ./out beside this file.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if Path("/output").is_dir() else str(HERE / "out")
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, Path(out_dir) / "entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
