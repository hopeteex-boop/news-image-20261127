#!/usr/bin/env python3
"""Entry point for the news-image-20261127 make.fun entry.

Copies the generated briefing-board image (entry.png) into the output
directory the grader provides through MAKEFUN_OUTPUT_DIR.

The image itself is drawn ahead of time by draw_news.py (PIL + DejaVu,
run locally); this entry point is standard library only, so it runs
standalone in the make.fun sandbox with no fonts or packages.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("missing entry image: " + src)
    # PNG signature + 1 MiB competition limit, checked before copying.
    with open(src, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry image is not a PNG: " + src)
    size = os.path.getsize(src)
    if size > 1048576:
        raise SystemExit("entry image over 1 MiB: %d bytes" % size)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote %s (%d bytes)" % (dst, size))


if __name__ == "__main__":
    main()
