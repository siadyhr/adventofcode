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


part2 = len(DFS_points())
print("Part 2\n", part2, sep="")
#06.25
