# https://adventofcode.com/2026/day/6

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
- pick arbitrary starting node and add to list
- while list is not empty
    - current list is a set
    - foreach node in set
        - do bfs and get dist to farthest node
    - use the node with least dist
    - n = floor(dist / x), min 1
        - running x = e works????
    - add all nodes n away from A to list
- this *should* converge to a node with least dist to its farthest eventually(?)
"""

# Returns dist D to farthest, and applicable nodes
# (all in floor(D/x), min 1)
def bfs(A: int) -> tuple[int, list[int]]:
    open = [(A, 0)]
    closed = {A: True}
    by_dist = {}
    max_dist = 0

    while open:
        # Get current
        light = open.pop(0)
        i = light[0]

        # Store in by_dist
        dist = light[1]
        by_dist[dist] = by_dist.get(dist, [])
        by_dist[dist].append(i)
        if dist > max_dist:
            max_dist = dist

        # Add applicable neighbors
        neighbors = grid[i]
        for n in neighbors:
            if n not in closed:
                open.append((n, dist + 1))
                closed[n] = True

    return max_dist, by_dist[max((max_dist // 2.718), 1)]   # LMAO

best_min_dist = 1000000
best_light = -1
S = [7]
while True:
    min_dist = 1000000
    new_S = []
    stop_iteration = True
    for light in S:
        D, cand_S = bfs(light)
        if D < min_dist:
            min_dist = D
            new_S = cand_S
        if D < best_min_dist:
            best_min_dist = D
            best_light = light
            stop_iteration = False
        # print(f"light: {light}, D: {D}, cand_S: {cand_S}")
    S = new_S
    # print(min_dist, S)
    if stop_iteration:
        break

print(f"{best_light} with D = {best_min_dist}")