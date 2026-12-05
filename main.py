"""Funniest Screenshot On Your Phone — entrypoint.

Copies the pre-rendered phone screenshot (entry.png, shipped in this
repository) to /output/entry.png, where the grader's gate checks it.
Stdlib only: no third-party imports, no network, no code read from
outside this repository.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert size <= 1_048_576, "entry.png over the 1 MiB gate cap"
    print("wrote", dst, size, "bytes")


if __name__ == "__main__":
    main()
