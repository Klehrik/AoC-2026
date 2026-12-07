# https://adventofcode.com/2026/day/3#part2

# from quadtree import *

grid = []
with open("input.txt") as f:
    for r in f:
        grid.append(r.strip())
grid_w = len(grid[0])
grid_h = len(grid)

# tree = QuadTree(grid_w, grid_h)

# nvm i dont care enough
# for each '#', check all '#' in down-right region (0 deg right inclusive, 90 deg directly down exclusive)

def check_if_tree(x: int, y: int) -> bool:
    if x >= 0 and x < grid_w:
        if y >= 0 and y < grid_h:
            return grid[y][x] == "#"
    return False

squares = 0
for j, r in enumerate(grid):
    indices = [i for i, c in enumerate(r) if c == "#"]
    count = len(indices)
    for i in range(count):
        top_left = indices[i]

        other = []
        for y in range(j, grid_h):
            for x in range(top_left + 1, grid_w):
                if check_if_tree(x, y):
                    other.append((x, y))

        # 'top left' point is `(top_left, j)`
        for top_right in other:
            dx = top_right[0] - top_left
            dy = top_right[1] - j
            ll_x = top_left - dy
            ll_y = j + dx
            lr_x = top_right[0] - dy
            lr_y = top_right[1] + dx
            if check_if_tree(ll_x, ll_y) and check_if_tree(lr_x, lr_y):
                squares += 1

print(squares)