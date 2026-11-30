#!/usr/bin/env python3
"""Entry for the make.fun news-image bounty (news-image-20261129).

Takes the entry.png bundled in this repository and places a copy at
/output/entry.png (or in the directory MAKEFUN_OUTPUT_DIR names; when
neither exists, ./out beside this file is used for a local trial run).
Only the standard library is used, nothing is fetched from the network,
and the result is fully deterministic: the bytes written out are exactly
the bytes of the bundled image, so repeated runs produce identical files.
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
