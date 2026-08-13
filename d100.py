#!/usr/bin/env python3
"""Roll one or more d100 dice."""

import random
import sys


def roll_d100(count: int = 1) -> list[int]:
    return [random.randint(1, 100) for _ in range(count)]


if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rolls = roll_d100(count)
    print(", ".join(str(r) for r in rolls))
