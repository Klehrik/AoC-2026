# https://adventofcode.com/2026/day/1

occurences = {}

with open("input.txt") as f:
    for n in f:
        n = n.strip()
        occurences[n] = occurences.get(n, 0) + 1

    # Most often
    occurences = dict(sorted(occurences.items(), key=lambda item: item[1], reverse=True))
    items = list(occurences.items())
    product = 1
    for i in range(3):
        product *= int(items[i][0])
    print(product)

    # Least often
    occurences = dict(sorted(occurences.items(), key=lambda item: item[1]))
    items = list(occurences.items())
    product = 1
    for i in range(3):
        product *= int(items[i][0])
    print(product)