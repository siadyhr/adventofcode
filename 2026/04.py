import sys
import functools

sys.setrecursionlimit(3000)

#06.48.00
part1 = 0
data = [line[:-1] for line in sys.stdin]
letters = "roygbv"

#print(data)

def check_instruction(instruction, word):
    for i in range(0, len(word), len(instruction)):
        seg = word[i:i + len(instruction)]
#        print(i, seg)
        if not all(
                x == y or y == "?" or x == "?"
                for x,y in zip(instruction, seg)
                ):
            return False
    return True

def generate_words(word):
    if "?" not in word:
        yield word
    else:
        for i, x in enumerate(word):
            if x != "?":
                continue
            else:
                for y in letters:
                    yield from generate_words(word[:i] + y + word[i+1:])

def try_instructions(instruction, word):
    if "?" not in instruction:
        return check_instruction(instruction, word)
    if not check_instruction(instruction, word):
        return False
    for i,x in enumerate(instruction):
        if x != "?":
            continue
        return any(
                try_instructions(instruction[:i] + y + instruction[i+1:], word)
                for y in letters
            )

def minlen(word):
    distincts = set(word)
#    if len(distincts) > 6 or (len(distincts) == 6 and "?" not in distincts):
#        return 6
#    if len(distincts) == 1 or (len(distincts) == 2 and "?" in distincts):
#        return 1
    for n in range(1, len(word)+1):
        raw_instruction = word[:n]
#        print("Trying", raw_instruction, n)
        if try_instructions(raw_instruction, word):
            return n

#        for instruction in generate_words(raw_instruction):
#            if check_instruction(instruction, word):
#                print(instruction, "worked!")
#                return n

for word in data:
    x = minlen(word)
#    print(x, word)
    part1 += x

print("Part 1\n", part1, sep="")
#07.12.30

part2 = minlen("".join(data))
print("Part 2\n", part2, sep="")
#07.31.45
