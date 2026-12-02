from get_input import get_input

inp = get_input()[0]

PATTERN = "roygbv"
# part 2: sorting

ORDER = "rvbgyo"
inp = sorted(inp, key=ORDER.index)

# part 1
out = 0
curr = 0

for c in inp:
    loc = PATTERN.index(c)
    out += (loc - curr - 1) % 6 + 1
    curr = loc
print(out)
