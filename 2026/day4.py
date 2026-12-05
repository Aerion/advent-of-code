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

def get_min_instructions_count(line: str):
    def is_repeated(midpoint: int):
        pattern_idx = 0

        # Holds pattern definitions as a color decision is taken for each pattern wildcard once we match a future match
        wildcards_overrides = {}

        # Check if the pattern repeats itself in the next part
        for i in range(midpoint, len(line)):            
            pattern_char = line[pattern_idx]
            if pattern_char == '?':
                pattern_char = wildcards_overrides.get(pattern_idx, '?')

            if line[i] == '?':
                # Accepts any pattern here, ok
                pass
            elif pattern_char == '?':
                # There is a wildcard, override it as it's a new match override
                wildcards_overrides[pattern_idx] = line[i]
            elif line[i] != pattern_char:
                return False

            pattern_idx += 1
            # Pattern stops before midpoint
            pattern_idx %= midpoint

        return True

    for i in range(1, len(line)):
        if is_repeated(i):
            return i

result = 0
line = "".join(data.splitlines())
min_instructions = get_min_instructions_count(line)
print(f"{min_instructions=} for {line}")
result += min_instructions

#################################################################
# No changes after this line
#################################################################

_end_time = time.time()
print(f"Result: {result} (in {timedelta(seconds=_end_time - _start_time)})", file=stderr)
if result is not None and EXAMPLE_IDX is None and data == puzzle.input_data:
    submit(result)
