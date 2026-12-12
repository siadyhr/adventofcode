import sys
import functools
import collections
import itertools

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

#@functools.cache
def reverse_eval(y, instruction):
    if instruction.split()[3] == "+":
        # y = x + a
        # Preimage: x = y - a
        return y - int(instruction.split()[4])
    else:
        # y = a - x
        # Preimage: x = a - y
        return int(instruction.split()[2]) - y

#@functools.cache
def eval_condition(x, condition):
    # condition is "acc ? a"
    if condition[4] == "<":
        return x < int(condition.split()[-1])
    return x > int(condition.split()[-1])

def generator_cache(f):
    cache = {}
    def cached_f(*args):
        if args not in cache:
            # Insert
            cache[args] = f(*args)
        # Duplicate (tee) to return
        cache[args], out = itertools.tee(cache[args])
        return out
    return cached_f

@generator_cache
def precessors(y, i):
    # Find precessors to instructions[i]
    if i < 0:
#        print("The end! return %s" % y)
        yield y
        return
    instruction = data[i]
#    print("Find precessor(s) to %s under %s (i = %s)" % (y, instruction, i))
    if not "if" in instruction:
#        print("This is a direct instruction continue on", reverse_eval(y, instruction))
        yield from precessors(reverse_eval(y, instruction), i-1)
    else:
#        print("Got an 'if'-instruction")
        # "if" instruction
        # y = (instruction) if (condition on instruction(y))
        # Possible preimages:
        # ] instruction*(y) if condition(instruction*(y))
        # ] y if not condition(y)
        condition = " ".join(instruction.split()[6:9])
        if not eval_condition(y, condition):
            yield from precessors(y, i-1)
        
        x = reverse_eval(y, " ".join(instruction.split()[:5]))
        if eval_condition(x, condition):
            yield from precessors(x, i-1)

class IntervalCollection:
    def __init__(self, data):
#        print("Make a new interval collection!")
#        print(data)
        self.data = self.join_intervals(sorted(data))

    def __len__(self):
        return sum(interval[1] - interval[0] + 1 for interval in self.data)

    def join_intervals(self, data):
        tmp = []
        i = 0
        while i < len(data):
            left, right = data[i]
            offset = 1
            while i+offset < len(data) and data[i+offset][0] <= right + 1:
                # right + 1 very important to join e.g. [0, 0] with [1, 1] -> [0, 1]
                right = data[i+offset][1]
                offset += 1
            i += offset
            tmp.append((left, right))
        return tmp

    def __str__(self):
        return str(self.data)

    def __repr__(self):
        return repr(self.data)

    def __iter__(self):
        return iter(self.data)

def intersect(interval, c, direction):
    # if direction is +: interval ^ [c, infty]
    # if direction is -: interval ^ [-infty, c]
    if direction == "+" and c <= interval[1]:
        return (max(c, interval[0]), interval[1])
    if direction == "-" and c >= interval[0]:
        return (interval[0], min(c, interval[1]))

def apply(instruction, interval):
#    print("apply", instruction, "to", interval)
    if "if" not in instruction:
#        print("Direct type instruction")
        # y = x + a or y = a-x
        if instruction.split()[3] == "+":
            # y = x + a <=> x = y - a
            a = int(instruction.split()[4])
            yield tuple(z - a for z in interval)
        else:
            # y = a - x <=> x = a - y
            a = int(instruction.split()[2])
#            print(interval, "->", (a - interval[1], a - interval[0]))
            yield (a - interval[1], a - interval[0])
    else:
#        print("'if' type instruction")
        # (instruction) if (condition)

        # Find the static part of the interval:
        # if condition is "x < c" it is interval ^ [c, infty]
        # otherwise, [-infty, c] ^ interval
        c = int(instruction.split()[-3])
        comparator = instruction.split()[-4]
        static_part = intersect(interval, c, "+" if comparator == "<" else "-")
#        print("Static part is", static_part)
        if static_part is not None:
            yield static_part

        # Now take the preimage and intersect with the interval
#        print("calculate preimage of", interval, "using instruction", " ".join(instruction.split()[:5]))
        raw_preimage = next(apply(" ".join(instruction.split()[:5]), interval))
#        print(raw_preimage)
        # Needs to be intersected with the _actual_ condition
        # interval.
        # x<c = ^[-infty, c-1]
        actual_preimage = intersect(
                raw_preimage,
                c-1 if comparator == "<" else c+1,
                "-" if comparator == "<" else "+"
                )
        if actual_preimage is not None:
            yield actual_preimage

def interval_precessors(intervals, i):
#    print("pre to", intervals, i, type(intervals))
#    for interval in intervals:
#        print(">", interval, type(interval))
    if i < 0:
        return intervals
    return IntervalCollection([
        precessor
        for interval in intervals
        for precessor in 
        interval_precessors(
            IntervalCollection(x for x in apply(data[i], interval)),
            i-1
        )
        ])

def BFS_intervals():
    preimage = IntervalCollection([[2026, 2026]])
    for i, instruction in enumerate(data[::-1]):
        print(int(100*i/len(data)), "%")
#        print("Now apply instruction:", instruction, "to the intervals", preimage)
#        for interval in preimage:
#            print("On the interval", interval, "we get...")
#            print(">", list(apply(instruction, interval)))
        preimage = IntervalCollection([
            new_interval
            for interval in preimage
            for new_interval in apply(instruction, interval)
            ])
        print("New preimage!")
        print(len(preimage))
        print(max(y-x for x,y in preimage))
    return preimage

#data = data[-2:]
def DFS_points():
    good_values = set()
    for instruction in data:
        for x in precessors(2026, len(data)-1):
            good_values.add(x)
            if len(good_values) % 10000 == 0:
                print("%sk" % (len(good_values)//1000))
    #        print(">", x)
    return good_values

def DFS_intervals():
    return interval_precessors(IntervalCollection([[2026, 2026]]), len(data)-1)

#part2 = len(DFS_points())
part2 = len(BFS_intervals())
#part2 = len(DFS_intervals())
print("Part 2\n", part2, sep="")
#06.25
