# https://adventofcode.com/2026/day/5#part2

import math

buttons = []
with open("input.txt") as f:
    buttons = f.readline().split()
    for i in range(len(buttons)):
        buttons[i] = buttons[i].strip("[]")

def press(value: int, btn: str) -> int:
    new = 0

    if "*" in btn:
        new = value * int(btn.lstrip("*"))
    elif "/" in btn:
        new = math.floor(value / int(btn.lstrip("/")))
    elif "->" in btn:
        params = btn.split("->")
        new = int(str(value).replace(params[0], params[1]))
    elif btn == "oct":
        new = int(format(value, "o"))
    elif btn == "bksp":
        s = str(value)[:-1]
        if not s:
            new = 0
        else:
            new = int(s)
    else:
        new = int(str(value) + btn)

    if new > 9999:
        return value
    return new

"""
- Check all permutations (w/ replacement) of size 1, 2, 3, etc.
- If adding a new button does nothing, that whole branch can be killed

EDIT
- Just keep a list of running values and keep
  adding buttons to see if they change the values
"""

total = 0
nums = {}

perms = [0]
while perms:
    perm = perms.pop(0)
    for b in buttons:
        new = press(perm, b)
        if new != perm:
            if not (new in nums):
                nums[new] = True
                total += new
                perms.append(new)
print(total)

# a = 9
# a = press(a, "9")
# a = press(a, "9->1")
# a = press(a, "/3")
# a = press(a, "*9")
# a = press(a, "oct")
# a = press(a, "bksp")
# print(a)  # 3

# class Node:
#     def __init__(self):
#         self.value = 0      ## Accumulated value up to this point
#         self.branches = {}  ## Key is another button index; can either be another Node or None (do not check further)

# total = 0
# nums = {}

# tree = Node()
# tree.branches = {
#     4: Node(),
#     8: Node(),
# }

# def recurse(node: Node):


# for n in range(12):
#     pass

    # perms = list(product(buttons, repeat=n)) # All possible combinations (Cartesian product of length n)
    # for p in perms:
    #     a = 0
    #     for b in p:
    #         a = press(a, b)
    #     if not (a in nums):
    #         nums[a] = True
    #         total += a
# print(total)