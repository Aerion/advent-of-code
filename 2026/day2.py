#!/usr/bin/env python

from aocd import puzzle, submit
from collections import defaultdict, deque
from dataclasses import dataclass, field
from datetime import timedelta
from functools import cache
from rich import print
from sys import stderr
from typing import Optional
import time

EXAMPLE_IDX = None
_start_time = time.time()

data = (puzzle.examples[EXAMPLE_IDX] if EXAMPLE_IDX is not None else puzzle).input_data
if EXAMPLE_IDX == 0:
    # Override data if needed
    # data = """REPLACE_ME"""
    pass

print(f"Puzzle #{puzzle.day}", file=stderr)

if EXAMPLE_IDX is not None:
    print(f"Using example #{EXAMPLE_IDX} data", file=stderr)
else:
    print(f"Using PROD data", file=stderr)

#################################################################
# No changes before this line
#################################################################

colors_str = "roygbv"
colors_idx = {v:i for i, v in enumerate(x for x in colors_str)}
print(colors_idx)

def get_distance(start: str, end: str):
    start_idx = colors_idx[start]
    end_idx = colors_idx[end]

    if end_idx == start_idx:
        return len(colors_idx)

    return (end_idx - start_idx + len(colors_idx)) % len(colors_idx)

print(get_distance("r", "r"), 6)
print(get_distance("r", "o"), 1)
print(get_distance("v", "b"), 5)

colors_counter = defaultdict(int)
colors_count = 0
for char in data.splitlines()[0]:
    colors_counter[char] += 1
    colors_count += 1

pos = "r"
result = 0

for _ in range(colors_count):
    pos_idx = colors_idx[pos]

    for i in range(len(colors_idx)):
        candidate = colors_str[(pos_idx - i + len(colors_idx)) % len(colors_idx)]

        if colors_counter[candidate] > 0:
            result += get_distance(pos, candidate)

            colors_counter[candidate] -= 1
            pos = candidate
            break

#################################################################
# No changes after this line
#################################################################

_end_time = time.time()
print(f"Result: {result} (in {timedelta(seconds=_end_time - _start_time)})", file=stderr)
if result is not None and EXAMPLE_IDX is None and data == puzzle.input_data:
    submit(result)
