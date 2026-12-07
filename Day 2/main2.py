# https://adventofcode.com/2026/day/2#part2

program = ""
with open("input.txt") as f:
    program = f.readline()

# Starting at 'r', so just put them in order: 'rvbgyo'

chars = {}

for c in program:
    chars[c] = chars.get(c, 0) + 1

# Spacing between duplicates is 6,
# transition to next waypoint type is less than 6
#   (just count from current type to next best type)
print(
    chars["r"] * 6 +
    5 + (chars["v"] - 1) * 6 +
    # chars["b"] * 4 +  Don't have any "b"
    4 + (chars["g"] - 1) * 6 +
    5 + (chars["y"] - 1) * 6 +
    5 + (chars["o"] - 1) * 6
)