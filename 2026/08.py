import sys
import functools
import collections

#06.47
seed = input().split()[1]
start = int(input().split()[-1])
length = int(input().split()[-1])

def extender(seed, n):
    return seed + seed[n-1:2*n-1][::-1]

def password_generator(seed, start, length):
    extended_seed = seed
    n = 1
    while len(extended_seed) < start + length:
        extended_seed = extender(extended_seed, n)
        n += 1
    return extended_seed[start-1:start-1+length]

part1 = password_generator(seed, start, length)

print("Part 1\n", part1, sep="")
#06.54

def password_generator2(seed, start, length):
    pass
