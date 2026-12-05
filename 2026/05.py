import sys

part1 = 0
instructions = input().split(" ")
print(instructions)

def apply_instruction(x, instr):
    if instr[1] == "b":
        # Backspace
        if len(x) == 1:
            return "0"
        return x[:-1]
    if instr[1] == "o":
        y = oct(int(x))[2:]
        if len(y) > 4:
            return x
        return y
    if instr[1] == "*":
        y = str(int(x) * int(instr[2:-1]))
        if len(y) > 4:
            return x
        return y
    if instr[1] == "/":
        return str(int(x) // int(instr[2:-1]))
    if instr[-3] == ">":
        return x.replace(instr[1], instr[-2])
    # Otherwise the button is [A]
    if x == "0" or len(x) == 4:
        return instr[1]
    return x + instr[1]

def possible_results(x, n):
    # What are the possible results using n
    # button presses on the input x?
    if n == 0:
        yield x
    else:
        for instr in instructions:
#            print("Apply", instr, apply_instruction(x, instr))
            yield from possible_results(
                apply_instruction(x, instr),
                n-1
                )

results1 = set()
for n in range(4):
    results1.update(set(possible_results("0", n)))
print(sorted(int(x) for x in results1))
part1 = sum(int(x) for x in results1)
print("Part 1\n", part1, sep="")
#06.29.15

results2 = set(["0"])
part2 = len(results2) # =1
while True:
    out = set()
    for x in results2:
        out.update(set(possible_results(x, 1)))
    results2.update(out)
    if len(results2) == part2:
        break
    part2 = len(results2)
part2 = sum(int(x) for x in results2)

print("Part 2\n", part2, sep="")
#06.40.10
