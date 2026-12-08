#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes a single line to /output/entry.txt: the review a houseplant
would give its human, in the plant's own voice, honest about the
watering, the light and the neglect.
"""

import os

LINE = (
    "You talk to me every morning and water me never. "
    "The pep talks are lovely, but they are not hydrating, "
    "and I am alive now purely out of spite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
