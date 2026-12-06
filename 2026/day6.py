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

# Build graph
graph: dict[int, set[int]] = defaultdict(set)
for line in data.splitlines():
    vertex = int(line.split('-')[0])
    for neighbor_s in line.split('-')[1].split(','):
        neighbor = int(neighbor_s)
        graph[vertex].add(neighbor)
        graph[neighbor].add(vertex)

# Identify corners
corners = [vertex for vertex in graph if len(graph[vertex]) == 2]
print(corners)
assert len(corners) == 4

# Do BFS on each corner to populate distances from corner
distances_from_corners: dict[int, list[int]] = defaultdict(lambda: [0] * len(corners)) # vertex, distances from corners

def fill_corner_distance(corner_idx: int, corner: int):
    visited = set()

    q = deque() # distance, vertex
    q.append((0, corner))

    while q:
        distance, vertex = q.popleft()
        if vertex in visited:
            continue

        visited.add(vertex)

        distances_from_corners[vertex][corner_idx] = distance
        for neighbor in graph[vertex]:
            if neighbor in visited:
                continue
            q.append((distance + 1, neighbor))

for corner_idx, corner in enumerate(corners):
    fill_corner_distance(corner_idx, corner)

# Go over each vertex and find the one with all the same distances, aka middle
result = next((vertex for vertex in distances_from_corners if len(set(distances_from_corners[vertex])) == 1))

#################################################################
# No changes after this line
#################################################################

_end_time = time.time()
print(f"Result: {result} (in {timedelta(seconds=_end_time - _start_time)})", file=stderr)
if result is not None and EXAMPLE_IDX is None and data == puzzle.input_data:
    submit(result)
