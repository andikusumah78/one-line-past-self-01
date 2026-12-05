#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line, addressed to my past self moments before the
trade I regret most, to /output/entry.txt. Pure Python 3.13 standard
library, no network, deterministic output.
"""

import os

ENTRY = (
    "Hey, past me \u2014 that 3 a.m. \u2018guaranteed 10x\u2019 coin you\u2019re about to "
    "ape your whole paycheck into? It dumps 90% by Friday and never comes "
    "back. Close the tab, keep the rent money, go to sleep."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
