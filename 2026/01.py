import sys

#07.54
part1 = 0
import collections
import functools
data = collections.Counter(int(line[:-1]) for line in sys.stdin)
part1 = functools.reduce(lambda x,y: x*y, [x[0] for x in data.most_common(3)])
print("Part 1\n", part1, sep="")
#07.59.45

part2 = functools.reduce(
        lambda x,y: x*y,
        [x[0] for x in sorted(data.items(), key=lambda x: x[1])[:3]]
    )
print("Part 2\n", part2, sep="")
#08.03.40
