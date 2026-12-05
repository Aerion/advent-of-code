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

"""
   1          2         3
1  2  3    1  2  3   1  2  3
"""

buttons = []
for line in data.splitlines()[0].split(' '):
    line = line[1:-1] # Remove brackets

    if line[0] == '*':
        # Multiply
        multiplier = int(line[1:])
        buttons.append(lambda screen, multiplier=multiplier: screen * multiplier)
    elif len(line) > 1 and line[1] == '-':
        # Replace
        prev = line[0]
        new = line[3]
        buttons.append(lambda screen, prev=prev, new=new: int(str(screen).replace(prev, new)))
    elif line[0] == '/':
        # Divide
        divider = int(line[1:])
        buttons.append(lambda screen, divider=divider: screen // divider)
    elif line[0] == 'o':
        # Octal
        buttons.append(lambda screen: int(oct(screen)[2:]))
    elif line[0] == 'b':
        # Backspace
        buttons.append(lambda screen: screen // 10)
    else:
        val = int(line)
        buttons.append(lambda screen, val=val: screen * 10 + val)

visited_screens_options: set[tuple[int, int]] = set() # Screen, available keypress
resulting_numbers: set[int] = set()
cached_operation = {}

def get_screen_update(screen: int, keypress: int):
    cache_key = (screen, keypress)
    if cache_key not in cached_operation:
        cached_operation[cache_key] = buttons[keypress](screen)

    return cached_operation[cache_key]

def visit_all_buttons(screen: int, available_keypresses: int):
    cache_key = (screen, available_keypresses)
    if cache_key in visited_screens_options:
        return

    visited_screens_options.add(cache_key)

    for btn_idx in range(len(buttons)):
        new_screen = get_screen_update(screen, btn_idx)
        if new_screen > 9999:
            continue
        if available_keypresses == 1:
            resulting_numbers.add(new_screen)
        else:
            visit_all_buttons(new_screen, available_keypresses - 1)
        

visit_all_buttons(0, 500)
result = sum(x for x in resulting_numbers)

#################################################################
# No changes after this line
#################################################################

_end_time = time.time()
print(f"Result: {result} (in {timedelta(seconds=_end_time - _start_time)})", file=stderr)
if result is not None and EXAMPLE_IDX is None and data == puzzle.input_data:
    submit(result)
