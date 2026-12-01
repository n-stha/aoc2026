from collections import Counter
from get_input import get_input
from math import prod

counts = Counter(get_input()).most_common()

part1 = prod(int(e) for e, _ in counts[:3])
part2 = prod(int(e) for e, _ in counts[-3:])

print(part1, part2)
