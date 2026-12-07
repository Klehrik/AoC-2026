# https://adventofcode.com/2026/day/5

import math
from itertools import product

buttons = []
with open("input.txt") as f:
    buttons = f.readline().split()
    for i in range(len(buttons)):
        buttons[i] = buttons[i].strip("[]")

def press(value: int, btn: str) -> int:
    if "*" in btn:
        return value * int(btn.lstrip("*"))
    elif "/" in btn:
        return math.floor(value / int(btn.lstrip("/")))
    elif "->" in btn:
        params = btn.split("->")
        return int(str(value).replace(params[0], params[1]))
    elif btn == "oct":
        return int(format(value, "o"))
    elif btn == "bksp":
        s = str(value)[:-1]
        if not s:
            return 0
        return int(s)
    else:
        return int(str(value) + btn)

# a = 9
# a = press(a, "9")
# a = press(a, "9->1")
# a = press(a, "/3")
# a = press(a, "*9")
# a = press(a, "oct")
# a = press(a, "bksp")
# print(a)  # 3

total = 0
nums = {}
perms = list(product(buttons, repeat=3)) # All possible triples (Cartesian product of length 3)
for p in perms:
    a = 0
    for b in p:
        a = press(a, b)
    if not (a in nums):
        nums[a] = True
        total += a
print(total)