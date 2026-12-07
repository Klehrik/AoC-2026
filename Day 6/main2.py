# https://adventofcode.com/2026/day/6#part2

import math

lights: dict[int, list[int]] = {}
with open("input.txt") as f:
    for l in f:
        arr = l.strip().split("-")
        this = int(arr[0])
        other = [int(o) for o in arr[1].split(",")]
        lights[this] = other

grid: dict[int, list[int]] = {}
for k, v in lights.items():
    if k not in grid:
        grid[k] = []
    for other in v:
        if other not in grid[k]:
            grid[k].append(other)
        if other not in grid:
            grid[other] = []
        grid[other].append(k)

# print(len(grid))              # 1681
# print(math.sqrt(len(grid)))   # 41

"""
so it doesn't actually matter what orientation the grid is initially constructed
- can always be rotated to the correct orientation using the 3 lights
- need 3 cause 2 makes a 1D line which you can rotate the grid plane around
- can also construct at any coordinates and just offset to match the lights

process:
- pick arbitrary corner node to start
    - corner is denoted as top-left, so its values will be right and down
    - needs to be a corner cause with 3+ neighbors it's very hard to
      know what orientation in relation to each other
- each propagation will be a node that needs to select remaining 2 neighbor directions
    - select one to be down, and see if that neighbor meshes correctly to the left
      if not, it was the wrong selection, so just do the other
- EDIT: 2nd row onwards can check the node on the right too, so just propagate downwards

notes:
- since starting from top-left, can just propagate down and right
    - ergo no need to keep track of `closed`
"""

# Find an arbitrary corner
A = -1
for k, v in grid.items():
    if len(v) <= 2:
        A = k
        break

# class Node:
#     def __init__(self) -> None:
#         self.left:  int = -1
#         self.right: int = -1
#         self.up:    int = -1
#         self.down:  int = -1

GRID_SIZE = 41

open: list[tuple[int, tuple[int, int]]] = [(A, (0, 0))]
open_queue: list[tuple[int, tuple[int, int]]] = []   # Queue of next open 1 row below
grid2: dict[tuple[int, int], int] = {
    (0, 0): A
}
pos_lookup: dict[int, tuple[int, int]] = {}

def left(pos: tuple[int, int]) -> int:
    x, y = pos
    x -= 1
    if x < 0:
        return -1
    return grid2[(x, y)]

def right(pos: tuple[int, int]) -> int:
    x, y = pos
    x += 1
    if x >= GRID_SIZE:
        return -1
    return grid2[(x, y)]

def up(pos: tuple[int, int]) -> int:
    x, y = pos
    y -= 1
    if y < 0:
        return -1
    return grid2[(x, y)]

def down(pos: tuple[int, int]) -> int:
    x, y = pos
    y += 1
    if y >= GRID_SIZE:
        return -1
    return grid2[(x, y)]

while open:
    # Get current
    data = open.pop(0)
    i = data[0]
    pos = data[1]
    neighbors = [n for n in grid[i]]

    pos_lookup[i] = pos

    # Filter out top and left neighbors
    _left = left(pos)
    _up = up(pos)
    # prev = [n for n in neighbors]
    if _left != -1 and _left in neighbors:
        neighbors.remove(_left)
    if _up != -1 and _up in neighbors:
        neighbors.remove(_up)
    # print(f"{i} {pos} L{(pos[0] - 1, pos[1])}:{_left} U{(pos[0], pos[1] - 1)}:{_up} {prev} -> {neighbors}")

    down_pos = (pos[0], pos[1] + 1)
    right_pos = (pos[0] + 1, pos[1])

    match len(neighbors):
        # Choose a remaining neighbor (of 2) to be down
        # and check if that works
        #   left of potential position (down) should be in the neighbor's neighbors
        # Otherwise place it right instead
        case 2:
            first = neighbors[0]
            second = neighbors[1]
            first_neighbors = grid[first]
            
            # if i == 364:
            #     print("  364 logging:")
            #     print(f"  first:{first}")
            #     print(f"  LD:{left(down_pos)}")
            #     print(f"  {first_neighbors}")

            if left(down_pos) in first_neighbors:
                open_queue.append((first, down_pos))
                open.append((second, right_pos))
                grid2[down_pos] = first
                grid2[right_pos] = second
                # print(f"  R:{second} D:{first}")
            else:
                open.append((first, right_pos))
                open_queue.append((second, down_pos))
                grid2[right_pos] = first
                grid2[down_pos] = second
                # print(f"  R:{first} D:{second}")

        # End of row, so place the only remaining neighbor down
        case 1:
            first = neighbors[0]
            open_queue.append((first, down_pos))
            grid2[down_pos] = first

    # if not open:
        # print(open_queue)
        # open = open_queue
        # open_queue = []

open = open_queue
open_queue = []

# 2nd row onwards
# Just keep propagating downwards
while open:
    # Get current
    data = open.pop(0)
    i = data[0]
    pos = data[1]
    neighbors = [n for n in grid[i]]

    pos_lookup[i] = pos

    # Filter out top, left, and right neighbors
    _left = left(pos)
    _right = right(pos)
    _up = up(pos)
    # prev = [n for n in neighbors]
    if _left != -1 and _left in neighbors:
        neighbors.remove(_left)
    if _right != -1 and _right in neighbors:
        neighbors.remove(_right)
    if _up != -1 and _up in neighbors:
        neighbors.remove(_up)
    # print(f"{i} {pos} L{(pos[0] - 1, pos[1])}:{_left} U{(pos[0], pos[1] - 1)}:{_up} {prev} -> {neighbors}")

    down_pos = (pos[0], pos[1] + 1)
    # right_pos = (pos[0] + 1, pos[1])

    if neighbors:
        remaining = neighbors[0]
        open.append((remaining, down_pos))
        grid2[down_pos] = remaining

# Validate
# for pos, i in grid2.items():
#     _right = right(pos)
#     if _right != -1 and _right not in grid[i]:
#         print(f"light {i} {pos}, neighbors: {grid[i]}, R:{_right}")

print(grid2)
print("1:   ", pos_lookup[1])
print("2:   ", pos_lookup[2])
print("3:   ", pos_lookup[3])
print("2026:", pos_lookup[2026])