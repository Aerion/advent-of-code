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
        pwd_start = int(elt) - 1
    else:
        pwd_len = int(elt)

buffer = list(seed)

# extend the seed until we can read the pwd (pwd_len + start)
step = 1
while len(buffer) < pwd_start + pwd_len:
    end = step * 2 - 2
    for i in range(step):
        buffer.append(buffer[end - i])

    step += 1

result = "".join(buffer[pwd_start:pwd_start+pwd_len])
#################################################################
# No changes after this line
#################################################################

_end_time = time.time()
print(f"Result: {result} (in {timedelta(seconds=_end_time - _start_time)})", file=stderr)
if result is not None and EXAMPLE_IDX is None and data == puzzle.input_data:
    submit(result)
