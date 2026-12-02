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
part2 = sum(6*(x-1) for x in data2.values())

# Distance from steps between letters
steps = sorted(data2.keys(), key = lambda x : "roygbv".index(x))
if "r" not in steps:
    print("Warning!")
x = "r"
while steps:
    y = steps.pop()
    if y == "r":
        break
    part2 += d(x, y)
    print("%s->%s (%s)" % (x, y, d(x, y)))
    x = y
part2 += 6
print("Part 2\n", part2, sep="")
#06.25
