#!/usr/bin/env python3
"""Entry for make.fun news-image-20261207: copy entry.png to /output/entry.png."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"


def main():
    with open(SRC, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise SystemExit(f"{SRC} is not a PNG")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(DST)
    if size != os.path.getsize(SRC):
        raise SystemExit("copy size mismatch")
    print(f"wrote {DST} ({size} bytes)")


if __name__ == "__main__":
    main()
