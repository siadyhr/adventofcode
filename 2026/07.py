import sys
import functools
import collections

part1 = 0
locations = {}
for line in sys.stdin:
    obj = line.split()[0]
    if "is at" in line:
        coord = tuple(map(int, line.split()[-1].split(",")))
        locations[obj] = ("exact", coord)
    elif "between" in line:
        locations[obj] = ("between", line.split()[3::2])
    else:
        # from
        coord = tuple(map(int, line.split()[2].split(",")))
        locations[obj] = ("from", (line.split()[-1], coord))

@functools.cache
def get_ubi(label):
    try:
        if locations[label][0] == "exact":
            return locations[label][1]
        if locations[label][0] == "from":
            return tuple(
                    x+y for x,y in zip(
                        locations[label][1][1],
                        get_ubi(locations[label][1][0])
                    )
                )
        if locations[label][0] == "between":
            return tuple(
                    (x+y)//2 for x,y in zip(
                        get_ubi(locations[label][1][0]),
                        get_ubi(locations[label][1][1])
                    )
                )
    except KeyError:
        return (0, 0)


#print(locations)
#print(get_ubi("D"))
part1 = get_ubi("SHOVEL")
print("Part 1\n", part1, sep="")
#06.14.30

part2 = 0
print("Part 2\n", part2, sep="")
#06.25
