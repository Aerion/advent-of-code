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

# Try to find a corner for which the coordinates make sense
for tl_idx, topleft_corner in enumerate(corners):
    # Find the opposite corner, it's the farthest
    bottomright_corner = max(corners, key=lambda corner: distances_from_corners[corner][tl_idx])
    br_idx = corners.index(bottomright_corner)

    for tr_idx, topright_corner in enumerate(corners):
        if topright_corner in [topleft_corner, bottomright_corner]:
            continue
        bl_idx = list({0,1,2,3} - {tl_idx, br_idx, tr_idx})[0]

        # Fill coordinates according to this origin
        coordinates: dict[int, tuple(int, int)] = {}

        q = deque()
        q.append((0, 0, topleft_corner))

        while q:
            r, c, vertex = q.popleft()
            if vertex in coordinates:
                continue

            coordinates[vertex] = (r, c)
            cur_dist = distances_from_corners[vertex]

            for neighbor in graph[vertex]:
                if neighbor in coordinates:
                    continue

                neig_dist = distances_from_corners[neighbor]
                if neig_dist[tr_idx] < cur_dist[tr_idx] and neig_dist[br_idx] < cur_dist[br_idx]:
                    # Neighbor is to the right of cur
                    q.append((r, c + 1, neighbor))
                    continue
                if neig_dist[tl_idx] < cur_dist[tl_idx] and neig_dist[bl_idx] < cur_dist[bl_idx]:
                    # Neighbor is to the left of cur
                    q.append((r, c - 1, neighbor))
                    continue
                if neig_dist[tl_idx] < cur_dist[tl_idx] and neig_dist[tr_idx] < cur_dist[tr_idx]:
                    # Neighbor is to the top of cur
                    q.append((r - 1, c, neighbor))
                    continue
                if neig_dist[bl_idx] < cur_dist[bl_idx] and neig_dist[br_idx] < cur_dist[br_idx]:
                    # Neighbor is to the top of cur
                    q.append((r - 1, c, neighbor))
                    continue

                raise "Impossible"

        r_offset = 47 - coordinates[1][0]
        c_offset = 30 - coordinates[1][1]

        found = True
        for key, expected_r, expected_c in [
            (1, 47, 30),
            (2, 29, 59),
            (3, 56, 35),
        ]:
            r, c = coordinates[key]
            if r+r_offset != expected_r or c+c_offset != expected_c:
                found = False
                break

        if not found:
            continue
        for key in [1,2,3, 2026]:
            key_r, key_c = coordinates[key]
            r = key_r + r_offset
            c = key_c + c_offset
            print(key, r, c)

            if key == 2026:
                result = f"{r},{c}"

        print(f"{topleft_corner=} {bottomright_corner=} {topright_corner=}")
        

#################################################################
# No changes after this line
#################################################################

_end_time = time.time()
print(f"Result: {result} (in {timedelta(seconds=_end_time - _start_time)})", file=stderr)
if result is not None and EXAMPLE_IDX is None and data == puzzle.input_data:
    submit(result)
