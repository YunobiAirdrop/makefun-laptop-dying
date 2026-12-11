"""Last words of a laptop dying at 1% battery.

One spiteful final act, three precise figures, a named owner,
and a short consequence that keeps happening after the screen
goes dark: the office printer is warming up.
"""

import os

# Revised: 118 chars was near the cap and the flickering screen is
# already given by the brief, so that setup clause is cut. At 96
# chars the line is short and sharp, and "It's" lands faster than
# "It is" as the closing consequence.
LINE = (
    "1%, Dave: I sent your 3:47 a.m. search history to the "
    "office printer. 61 pages. It's warming up."
)

assert 1 <= len(LINE) <= 120, len(LINE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
