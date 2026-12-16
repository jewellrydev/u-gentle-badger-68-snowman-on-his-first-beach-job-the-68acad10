#!/usr/bin/env python3
"""Snowman on his first beach job: the melting ice-cream seller.

One-glance gag: he is proudly scooping the ice cream out of his own
belly, grinning like nothing is wrong while his boots float away
in the puddle he is becoming.

The picture ships beside this file as art.png (1024x1024 PNG, under
the 1 MiB gate). Running this program copies it to /output/entry.png,
the path the harness reads. Standard library only, so the run does
not depend on any image package being installed.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "art.png")
    # Fail loudly rather than ship a broken entry: the gate wants a whole
    # PNG of at most 1 MiB at 1024x1024, and art.png is built to that.
    with open(source, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "art.png is not a PNG"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    assert (width, height) == (1024, 1024), f"art.png is {width}x{height}"
    assert os.path.getsize(source) <= 1024 * 1024, "art.png over 1 MiB"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)
    print(f"wrote {dest} {width}x{height} {os.path.getsize(dest)} bytes")


if __name__ == "__main__":
    main()
