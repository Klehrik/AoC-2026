# https://adventofcode.com/2026/day/4

codes = []
with open("input.txt") as f:
    for c in f:
        codes.append(c.strip())

# return str is a new seq returned by filling in "?"s
#   Use as new comparison s1 if return bool is True
# invariant: len(s1) => len(s2)
def comp(s1: str, s2: str) -> tuple[bool, str]:
    # Compare each index and fill in "?"s
    seq = ""
    for i in range(len(s2)):
        c = s1[i]
        s2c = s2[i]
        if s2c != "?" and s2c != c:
            if c == "?":
                c = s2c
            else:
                return False, ""
        seq += c
    d = len(s1) - len(s2)
    if d > 0:
        seq += s1[-d:]  # Add rest of s1 if longer
    return True, seq

total = 0
for code in codes:
    length = len(code)

    # Run through every possible length
    # Stop early when a length works
    for i in range(length):
        size = i + 1
        seq = code[:size]

        success = True
        for j in range(size, length, size):
            success, new_seq = comp(seq, code[j:min(j + size, length)])
            # print(f"comp: {seq} | {code[j:min(j + size, length)]},  success: {success},  new_seq: {new_seq}")
            if not success:
                break
            seq = new_seq

        if success:
            print(seq) # + "\n")
            total += len(seq)
            break

print(total)