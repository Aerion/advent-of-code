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
    data = """#...#
.....
.....
.....
#...#"""
    pass

print(f"Puzzle #{puzzle.day}", file=stderr)

if EXAMPLE_IDX is not None:
    print(f"Using example #{EXAMPLE_IDX} data", file=stderr)
else:
    print(f"Using PROD data", file=stderr)

#################################################################
# No changes before this line
#################################################################

TREE = '#'

grid = []

for line in data.splitlines():
    grid.append([x for x in line])

R, C = len(grid[0]), len(grid)

def in_bounds(r: int, c: int):
    return 0 <= r < R and 0 <= c < C

def is_tree(r: int, c: int):
    return in_bounds(r, c) and grid[c][r] == TREE

print(R, C)
#print(grid)

result = 0
# For each tree, consider it as the top left part of the square
# Find the top right tree if it exists and then check the bottom ones
for r in range(R):
    for c in range(C):
        if is_tree(r, c):
            for c2 in range(c + 1, C):
                # top right
                if is_tree(r, c2):
                    dist = c2 - c
                    """
                    print(f"{r=}, {c=}, {dist=}")

                    if is_tree(r + dist, c):
                        print(f"{r+dist=}, {c=} is tree")
                    
                    if is_tree(r + dist, c2):
                        print(f"{r+dist=}, {c2=} is tree")
                    """
                    # bottom left, bottom right
                    if is_tree(r + dist, c) and is_tree(r + dist, c2):
                        result += 1

print(result)

#################################################################
# No changes after this line
#################################################################

_end_time = time.time()
print(f"Result: {result} (in {timedelta(seconds=_end_time - _start_time)})", file=stderr)
if result is not None and EXAMPLE_IDX is None and data == puzzle.input_data:
    submit(result)
