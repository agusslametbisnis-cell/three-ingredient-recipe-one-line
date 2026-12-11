"""One-line entry: a 3-ingredient home recipe that tastes expensive.

Writes the recipe line to /output/entry.txt for the make.fun gate
(UTF-8 text, 1 to 160 characters) and the pairwise judge.
"""

import os

ENTRY = (
    "Simmer 400g tinned tomatoes in 50g butter for 25 minutes, "
    "till sweet, brick-orange and silky; toss with 200g spaghetti "
    "and pasta water—trattoria velvet."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
