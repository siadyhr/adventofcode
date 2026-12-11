import sys
import functools
import collections

#07.51.30
part1 = 0
data = [
        line[:-1] + " else acc" 
        if "if" in line
        else line[:-1]
        for line in sys.stdin
    ]

acc = 2026
for line in data:
    acc = eval(" ".join(line.split()[2:]))
part1 = acc

print("Part 1\n", part1, sep="")
#07.56.30

part2 = 0
print("Part 2\n", part2, sep="")
#06.25
