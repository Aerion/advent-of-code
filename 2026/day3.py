#!/usr/bin/env python

from aocd import puzzle, submit
from collections import defaultdict, deque
from dataclasses import dataclass, field
from datetime import timedelta
from functools import cache
import math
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
    data = """.#...
....#
.....
#....
...#."""
    data = """..#..
.....
#...#
.....
..#.."""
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

def get_result(data):
    grid = []

    for line in data.splitlines():
        grid.append([x for x in line])

    R, C = len(grid), len(grid[0])

    def in_bounds(r: int, c: int):
        return 0 <= r < R and 0 <= c < C

    def is_tree(r: int, c: int):
        return in_bounds(r, c) and grid[r][c] == TREE

    def print_grid(*positions):
        prev_pos = {}
        for i, pos in enumerate(positions):
            print(pos)
            prev_pos[pos] = grid[pos[0]][pos[1]]
            grid[pos[0]][pos[1]] = str(i)
            print("\n".join("".join(line) for line in grid))
            print()

        print(grid)

        for pos, val in prev_pos.items():
            grid[pos[0]][pos[1]] = val
        

    print(R, C)
    #print(grid)

    result = 0
    # For each tree, consider it as the top left part of the square
    # Find the top right tree if it exists and then check the bottom ones
    for topleft_r in range(R):
        for topleft_c in range(C):
            if not is_tree(topleft_r, topleft_c):
                continue
        
            for topright_r in range(topleft_r, R):
                for topright_c in range(topleft_c + 1, C):
                    if not is_tree(topright_r, topright_c):
                        continue

                    # topright candidate found
                    offset_r = topright_r - topleft_r
                    offset_c = topright_c - topleft_c

                    bottomright_r = topright_r + offset_c
                    bottomright_c = topright_c - offset_r

                    bottomleft_r = topleft_r + offset_c
                    bottomleft_c = topleft_c - offset_r

                    #print_grid((topleft_r, topleft_c), (topright_r, topright_c), (bottomright_r, bottomright_c), (bottomleft_r, bottomleft_c))
                    if is_tree(bottomright_r, bottomright_c) and is_tree(bottomleft_r, bottomleft_c):
                        result += 1
    return result

def check(data, expected_result):
    print()

    print(data)
    res = get_result(data)
    if res == expected_result:
        print("OK")
        print()
    else:
        print(f"Expected {expected_result} got {res}")
        exit(1)

check("""#...#
.....
.....
.....
#...#""", 1)

check(""".#...
....#
.....
#....
...#.""", 1)

check("""..#..
.....
#...#
.....
..#..""", 1)

check("""....#..
.......
#......
.......
......#
.......
..#....""", 1)

check("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""", 6)

check("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""", 6)

check("""#.###
.##.#
##.##
.#.#.
.##.#""", 5)

check("""#######
#######
#######
#######
#######
#######
#######""", 196)

result = get_result(data)
print(result)

#################################################################
# No changes after this line
#################################################################

_end_time = time.time()
print(f"Result: {result} (in {timedelta(seconds=_end_time - _start_time)})", file=stderr)
if result is not None and EXAMPLE_IDX is None and data == puzzle.input_data:
    submit(result)
