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
    data = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""
    pass

print(f"Puzzle #{puzzle.day}", file=stderr)

if EXAMPLE_IDX is not None:
    print(f"Using example #{EXAMPLE_IDX} data", file=stderr)
else:
    print(f"Using PROD data", file=stderr)

#################################################################
# No changes before this line
#################################################################

pretty = {
    '-': '\U00002500',
    '|': '\U00002502',
    'F': '\U0000256d',
    '7': '\U0000256e',
    'J': '\U0000256f',
    'L': '\U00002570',
    '#': '\U00002592',
    '.': '.',
}

DIRECTIONS = [
    (0, 1),
    (0, -1),
    (-1, 0),
    (1, 0),
]

TRACE_REQUIREMENTS = {
    # Which adjacent cells should be available
    '-': [(0, -1), (0, 1)],
    '|': [(-1, 0), (1, 0)],
    'F': [(1, 0), (0, 1)],
    '7': [(1, 0), (0, -1)],
    'J': [(-1, 0), (0, -1)],
    'L': [(-1, 0), (0, 1)],
}

TRACE_PRICE = {
    '.': 0,
    '#': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

def pretty_print(grid, ugly):
    for r in range(R):
        for c in range(C):
            val = grid[r][c]
            if not ugly:
                val = pretty[val]
            print(val, end='')
        print()
    print()

result = None
grid = []
for line in data.splitlines():
    grid.append([x for x in line])
R = len(grid)
C = len(grid[0])

def is_in_grid(r: int, c:int):
    return 0 <= r < R and 0 <= c < C

def get_possible_traces(grid, r: int, c: int):
    candidates = []

    incoming_edges = []
    for dir_r, dir_c in DIRECTIONS:
        inc_r, inc_c = dir_r + r, dir_c + c
        if not is_in_grid(inc_r, inc_c):
            continue
        if grid[inc_r][inc_c] == '#' or grid[inc_r][inc_c] == '.':
            continue
        if (-dir_r, -dir_c) in TRACE_REQUIREMENTS[grid[inc_r][inc_c]]:
            # Incoming edge from that neighbor, must satisfy it
            incoming_edges.append((dir_r, dir_c))

    if len(incoming_edges) > 2:
        # Impossible state
        return []

    for trace, requirements in TRACE_REQUIREMENTS.items():
        valid = True
        valid_requirements_count = 0

        if incoming_edges and any((inc_edge not in requirements for inc_edge in incoming_edges)):
            # Not respecting the incoming edges
            continue
        
        for dir_r, dir_c in requirements:                
            if not is_in_grid(dir_r + r, dir_c + c):
                valid = False
                continue

            neighbor = grid[dir_r + r][dir_c + c]
            if neighbor == '#':
                valid = False
                continue

            if neighbor == '.':
                # Could be anything, sure
                continue

            if (-dir_r, -dir_c) not in TRACE_REQUIREMENTS[neighbor]:
                # If it's a trace, we need to have a pipe in the opposite direction (e.g. if we check left, there must be a right one for the neighbor)
                valid = False
                continue

            # Valid trace neighbor
            valid_requirements_count += 1

        if not valid:
            continue

        if valid_requirements_count == len(requirements):
            # Both neighbors are traces and match exactly, so it's for sure this trace
            return [trace]

        # All requirements are valid, it's a possible candidate
        candidates.append(trace)

    return candidates
            

# Fill queue with initial candidates (empty cell)
q = deque()
for r in range(R):
    for c in range(C):
        if grid[r][c] == '.':
            q.append((r, c))

# While we have cells that could have a trace
# Check if there is a single trace that fits
while q:
    r, c = q.popleft()
    if grid[r][c] != '.':
        # Already computed
        continue

    possible_traces = list(get_possible_traces(grid, r, c))

    assert len(possible_traces) > 0

    if len(possible_traces) > 1:
        continue
    
    # If it fits, we influenced the neighbors so enque them as candidates
    # If we don't have a single choice, we can't act on it. It'll stay empty unless neighbors change and enqueue the cell
    grid[r][c] = possible_traces[0]

    for dir_r, dir_c in DIRECTIONS:
        next_r = dir_r + r
        next_c = dir_c + c
        if is_in_grid(next_r, next_c):
            q.append((next_r, next_c))

unknowns = []
for r in range(R):
    for c in range(C):
        if grid[r][c] == '.':
            unknowns.append((r, c))

obstacles_count = sum((1 if grid[r][c] == '#' else 0 for r in range(R) for c in range(C)))

def is_single_loop(grid, start_r, start_c):
    visited = 1

    dir_r, dir_c = TRACE_REQUIREMENTS[grid[start_r][start_c]][0]
    cur_r, cur_c = start_r + dir_r, start_c + dir_c
    while (cur_r, cur_c) != (start_r, start_c):
        if grid[cur_r][cur_c] == '.':
            # open loop, accept
            return True

        for new_dir in TRACE_REQUIREMENTS[grid[cur_r][cur_c]]:
            if new_dir != (-dir_r, -dir_c):
                # We go forward
                break
        dir_r, dir_c = new_dir
        cur_r, cur_c = cur_r + dir_r, cur_c + dir_c
        visited += 1

    # Full loop
    return visited == R * C - obstacles_count

import sys
sys.setrecursionlimit(5000)

def try_fill(grid, unknown_idx: int):
    # Try to fill the grid using the list of unknowns and backtrack if it's not working
    if unknown_idx >= len(unknowns):
        # We mapped everything
        return is_single_loop(grid, *unknowns[0])

    r, c = unknowns[unknown_idx]
    possible_traces = list(get_possible_traces(grid, r, c))

    if not possible_traces:
        # Impossible override, bad choice
        return False

    for possible_trace in possible_traces:
        grid[r][c] = possible_trace
        if is_single_loop(grid, r, c) and try_fill(grid, unknown_idx + 1):
            return True

        # Bad choice
        grid[r][c] = '.'
    return False

new_grid = []
for r in range(R):
    new_grid.append(grid[r][:])

assert try_fill(new_grid, 0)
grid = new_grid


result = 0
for r in range(R):
    for c in range(C):
        assert grid[r][c] != '.'
        result += TRACE_PRICE[grid[r][c]] * (1 + r + c * 1000)

pretty_print(grid, True)
pretty_print(grid, False)

#################################################################
# No changes after this line
#################################################################

_end_time = time.time()
print(f"Result: {result} (in {timedelta(seconds=_end_time - _start_time)})", file=stderr)
if result is not None and EXAMPLE_IDX is None and data == puzzle.input_data:
    submit(result)
