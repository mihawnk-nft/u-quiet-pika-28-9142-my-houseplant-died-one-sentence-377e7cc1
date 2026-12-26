#!/usr/bin/env python3
"""Write one sentence: a dead houseplant's excuse to its holidaying owner."""

import os

SENTENCE = (
    "You brought home a fridge magnet saying 'wish you were here,' which is "
    "what I whispered to the full watering can beside me for two weeks "
    "until I died."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
