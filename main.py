"""One line of Python that sorts a list without ever giving the sorter a name.

The trick is a lambda that receives itself as its first argument, so it can
call itself even though it was never assigned to a name. Each call picks the
first element as its pivot, splits the rest into the smaller-or-equal pile
and the larger pile, sorts both piles the same way, and stitches the three
pieces back together. An empty list sorts to itself, which is what stops the
splitting. Run this file and it writes the single line to /output/entry.txt.
"""

import os

LINE = "print((lambda f: f(f, [3, 1, 4, 1, 5, 9, 2, 6]))(lambda s, x: [] if not x else s(s, [i for i in x[1:] if i <= x[0]]) + [x[0]] + s(s, [i for i in x[1:] if i > x[0]])))"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")

# A write call can look fine while the bytes on disk end up different, so
# read the file back and stop the run loudly if it is not exactly the line
# we meant to store. A silent mismatch here would ship the wrong entry.
with open("/output/entry.txt", "r", encoding="utf-8") as fh:
    saved = fh.read()
if saved != LINE + "\n":
    raise SystemExit("entry.txt does not match the intended one-liner")
