# python-oneline

[![Best One Line of Python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Kopler12/python-oneline/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Kopler12/python-oneline/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that sorts a list without ever naming the sorting
function. The line is a quicksort written as a lambda that is handed to
itself, so it can call itself recursively even though it was never assigned
to a name: each call takes the first element as its pivot, splits the rest
into the smaller-or-equal pile and the larger pile, sorts both piles the
same way, and stitches pivot and piles back together. An empty list sorts
to itself, which is what stops the splitting. The demo list is the digits
of pi, `[3, 1, 4, 1, 5, 9, 2, 6]`, which come out as `[1, 1, 2, 3, 4, 5, 6, 9]`.

## Run it

```sh
python3 main.py
```

That writes the single line of Python to `/output/entry.txt`. The line
itself also runs on its own, for example with `python3 -c`, and prints the
sorted list.
