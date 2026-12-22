"""Entry for "The Strangest Gift Tag Under the Christmas Tree" on make.fun.

A kind tag on a homemade sweater. The knitter admits to being slow, and
the name still stitched on the front says how slow, and whose it was.

Revised once against the brief. The first version wrote the tag with no
checks. A tag has to name who it is for, sit on a single line and fit in
120 characters, so those are now tested before entry.txt is written, and
the file is read back afterwards.
"""

import os
import sys

CARD = 120  # characters that fit on the tag
TAG = (
    "To Beth, my new daughter-in-law: a hand-knit sweater."
    " I'm a slow knitter. Please ignore the \"Denise.\""
)


def check(tag):
    """Raises ValueError when the tag breaks one of the contest's terms."""
    if not tag.startswith("To "):
        raise ValueError("a gift tag says who it is for")
    if len(tag.splitlines()) != 1:
        raise ValueError("the tag must be one line")
    if len(tag) > CARD:
        raise ValueError("the tag is %d characters over" % (len(tag) - CARD))
    if tag.count('"') % 2:
        raise ValueError("a quotation mark is left open")


def main():
    try:
        check(TAG)
    except ValueError as why:
        sys.exit("nothing written: %s" % why)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(TAG)
    with open(path, encoding="utf-8", newline="") as back:
        if back.read() != TAG:
            sys.exit("entry.txt changed on the way to disk")


if __name__ == "__main__":
    main()
