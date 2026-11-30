#!/usr/bin/env python3
"""News-29 v2 entrypoint: copy the rendered broadsheet to the output dir.

Standard library only. Deterministic: the same bytes every run.
No network, no reading outside this repository.
"""
import os
import shutil
import sys


def _sweep(outdir):
    """Empty the output directory's CONTENTS; never remove the dir itself."""
    for name in os.listdir(outdir):
        path = os.path.join(outdir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    _sweep(outdir)
    with open(src, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1048576:
        raise SystemExit("entry.png exceeds 1 MiB")
    dst = os.path.join(outdir, "entry.png")
    with open(dst, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
