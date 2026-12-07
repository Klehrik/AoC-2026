# https://adventofcode.com/2026/day/2

program = ""
with open("input.txt") as f:
    program = f.readline()

# Offset from mod 6
waypoints = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

distance = 0
current_waypoint = 0

for c in program:
    waypoint = waypoints[c]
    w = waypoint
    if w <= current_waypoint:
        w += 6
    distance += (w - current_waypoint)
    current_waypoint = waypoint

print(distance)