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

"""
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

class Vertex:
    def __init__(self, name: str):
        self.name = name
        self.dependencies = []
        self.clients = set()
        self.x = None
        self.y = None
        self.offset_x = None
        self.offset_y = None

    def add_single_dependency(self, dependency, offset_x: int, offset_y: int):
        self.dependencies.append(dependency)
        self.offset_x = offset_x
        self.offset_y = offset_y

    def add_between_dependency(self, dep1, dep2):
        self.dependencies.append(dep1)
        self.dependencies.append(dep2)

    def set_position(self, x: int, y: int):
        self.x = x
        self.y = y

    def get_position(self):
        if self.x is None:
            if self.offset_x is not None:
                # Single dep
                dep_x, dep_y = self.dependencies[0].get_position()
                self.set_position(dep_x + self.offset_x, dep_y + self.offset_y)
            else:
                # Between
                dep1_x, dep1_y = self.dependencies[0].get_position()
                dep2_x, dep2_y = self.dependencies[1].get_position()

                self.set_position((dep1_x + dep2_x) // 2, (dep1_y + dep2_y) // 2)

        return (self.x, self.y)

vertices = {}
def get_or_create_vertex(name):
    if name not in vertices:
        vertices[name] = Vertex(name)

    return vertices[name]

result = None
for line in data.splitlines():
    is_parts = line.split(" is ")
    vertex = get_or_create_vertex(is_parts[0])
    name = vertex.name

    if is_parts[1][0] == 'a':
        # exact location
        xy_parts = is_parts[1][len("at "):].split(',')
        vertex.set_position(int(xy_parts[0]), int(xy_parts[1]))
        continue
    if is_parts[1][0] == 'b':
        # between
        vertices_parts = is_parts[1][len("between "):].split(" and ")
        dep1 = get_or_create_vertex(vertices_parts[0])
        dep2 = get_or_create_vertex(vertices_parts[1])
        vertex.add_between_dependency(dep1, dep2)
        dep1.clients.add(vertex)
        dep2.clients.add(vertex)
        continue
    # offset
    from_parts = is_parts[1].split(" from ")
    dep = get_or_create_vertex(from_parts[1])
    offset_parts = from_parts[0].split(",")
    vertex.add_single_dependency(dep, int(offset_parts[0]), int(offset_parts[1]))
    dep.clients.add(vertex)

x, y = vertices["SHOVEL"].get_position()
result = f"{x},{y}"

#################################################################
# No changes after this line
#################################################################

_end_time = time.time()
print(f"Result: {result} (in {timedelta(seconds=_end_time - _start_time)})", file=stderr)
if result is not None and EXAMPLE_IDX is None and data == puzzle.input_data:
    submit(result)
