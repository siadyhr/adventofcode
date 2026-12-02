import sys
import functools
import collections

part1 = 0
#data = (int(line[:-1]) for line in sys.stdin)
data = input()

@functools.cache
def d(x, y):
    order = "roygbv"
    out = (order.index(y) - order.index(x)) % 6
    if out == 0:
        return 6
    return out

part1 = sum(d(x, y) for x,y in zip("r"+data, data))
print("Part 1\n", part1, sep="")
#08.09.45

part2 = 0
data2 = collections.Counter(data)
# Distance from steps of length 6
# `6 +` because of the initial step r->r
# This only works because the input data contains r...
if "r" not in data2:
    print("Warning! r not in data")
part2 = 6 + sum(6*(x-1) for x in data2.values())

# Distance from steps between letters
# Always take the longest possible step
steps = sorted(data2.keys(), key = lambda x : "roygbv".index(x))
part2 += sum(d(y, x) for (x,y) in zip(steps[1:], steps[2:] + ["r"]))
print("Part 2\n", part2, sep="")
#06.25
