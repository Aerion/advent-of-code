#!/usr/bin/env python

from aocd import puzzle, submit
from collections import defaultdict, deque
from dataclasses import dataclass, field
from datetime import timedelta
from functools import cache
from os import getenv
from rich import print
from sys import stderr
from typing import Optional
from tqdm import tqdm
import math
import time

EXAMPLE_IDX = getenv("EX_IDX", 0)
if EXAMPLE_IDX in ["prod", "none"]:
    EXAMPLE_IDX = None # No example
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

result = None
for i, line in enumerate(data.splitlines()):
    elt = line.split(" ")[-1]
    if i == 0:
        seed = elt
    elif i == 1:
        pwd_start = int(elt) - 1 + 100000000000000
    else:
        pwd_len = int(elt)

max_step = 0
while max_step * (max_step + 1) / 2 < pwd_start + pwd_len + 1:
    max_step += 1
print(f"{max_step=}")

def get_max_from_step(step: int):
    return len(seed) + (step * (step + 1)) // 2

def get_step_from_pos(pos: int):
    def is_before(step: int):
        return get_max_from_step(step) <= pos

    l = 0
    r = max_step

    while r - l > 1:
        mid = l + (r - l) // 2
        if is_before(mid):
            l = mid
        else:
            r = mid

    return r

def get_letter(pos: int):
    if pos < 0:
        raise "Impossible"
    if pos < len(seed):
        return seed[pos]

    step = get_step_from_pos(pos)
    distance_from_end = get_max_from_step(step) - pos - 1

    prev_pos = step - 1 + distance_from_end
    return get_letter(prev_pos)


result = "".join((get_letter(i) for i in range(pwd_start, pwd_start + pwd_len)))
#################################################################
# No changes after this line
#################################################################

_end_time = time.time()
print(f"Result: {result} (in {timedelta(seconds=_end_time - _start_time)})", file=stderr)
if result is not None and EXAMPLE_IDX is None and data == puzzle.input_data:
    submit(result)
