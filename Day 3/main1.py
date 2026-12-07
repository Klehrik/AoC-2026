# https://adventofcode.com/2026/day/3

grid = []
with open("input.txt") as f:
    for r in f:
        grid.append(r.strip())

# Compare each '#' with the rest of '#' in its line
# Always compare only right + down to not double count
squares = 0
for j, r in enumerate(grid):
    indices = [i for i, c in enumerate(r) if c == "#"]
    count = len(indices)
    if count > 1:
        for a in range(count - 1):
            top_left = indices[a]
            for b in range(a + 1, count):
                top_right = indices[b]
                w = top_right - top_left
                y = j + w
                if y < len(grid) and grid[j + w][top_left] == "#" and grid[j + w][top_right] == "#":
                    squares += 1
print(squares)