import sys
import functools
import collections

part1 = 0
graph = {}
for line in sys.stdin:
    a = int(line.split("-")[0])
    bs = [int(x) for x in line.split("-")[1][:-1].split(",")]
    for b in bs:
        try:
            graph[a].add(b)
        except KeyError:
            graph[a] = set([b])
        try:
            graph[b].add(a)
        except KeyError:
            graph[b] = set([a])
#data = input()
#print(graph)

def trim(g):
    edges = []
    for v in g:
        if len(g[v]) < 4:
            edges.append(v)
    for v in edges:
        for w in g[v]:
            g[w] -= set([v])
        g.pop(v)

g = {x : y.copy() for x,y in graph.items()}
while len(g) > 1:
    trim(g)
part1 = g.popitem()[0]

print("Part 1\n", part1, sep="")
#08.03.43

#for x in [1,2,3]:
#    print(graph[x])

# First find a corner and order starting from there
# Then flip and offset
# (0, 0) corner:
x0 = min(graph, key=lambda x: len(graph[x]))
print(x0, graph[x0])
coords = {}
n = int(len(graph) ** 0.5)
grid = [n*[None] for _ in range(n)]

coords[x0] = (0, 0)
grid[0][0] = x0

print("Coordinateify")
# First fill the first line
j = 1
x = x0
while j < n:
    edge_neighbours = [y for y in graph[x] if len(graph[y]) < 4 and y not in coords]
    y = edge_neighbours[0] # 0 or -1 to change orientation...
    coords[y] = (0, j)
    grid[0][j] = y
    x = y
    j += 1

i = 1
while i < n:
    for j,x in enumerate(grid[i-1]):
        # Find neighbour straight "above"
        y = [y for y in graph[x] if y not in coords][0]
        #print(i, j, x, y)
        coords[y] = (i, j)
        grid[i][j] = y
    i += 1

#for line in grid:
#    print(line)
#print(coords)

for x in [1,2,3]:
    print(x, coords[x])

# Now find transformation to rotate back into place
# We have the data points coords[1], ..., coords[3]
# Trafo is of the form 

coords0 = {}
if len(graph) == 9:
    coords0[1] = (11, 20)
    coords0[2] = (10, 22)
    coords0[3] = (12, 20)
else:
    coords0[1] = (47, 30)
    coords0[2] = (29, 59)
    coords0[3] = (56, 35)

def cross(v, w):
    v = list(v)
    w = list(w)
    return v[0]*w[1] - v[1]*w[0]

v0_13 = tuple(y-x for y,x in zip(coords0[3],coords0[1]))
v0_12 = tuple(y-x for y,x in zip(coords0[2],coords0[1]))
given_orientation = cross(v0_12, v0_13)
v_13 = tuple(y-x for y,x in zip(coords[3],coords[1]))
v_12 = tuple(y-x for y,x in zip(coords[2],coords[1]))
orientation = cross(v_12, v_13)
print(given_orientation, orientation)
if (given_orientation > 0) != (orientation > 0):
    print("Wrong orientation; flip")

def rotate(g, c):
    # Turns out in my input that my algorithm above gives the correct rotation straight up
    pass

while (v0_12 != v_12) or (v0_13 != v_13):
    print("Wrong rotation")
    print(v_12, v_13)
    rotate(grid, coords)
    v_12 = tuple(y-x for y,x in zip(coords[2],coords[1]))
    v_13 = tuple(y-x for y,x in zip(coords[3],coords[1]))
# Now rotate until
# v_13 = v0_13 and v_12 = v0_12

offset = tuple(y - x for y,x in zip(coords0[1], coords[1]))
print("Offset:", offset)

part2 = 0
part2 = coords.get(2026, None)
part2 = tuple(x + y for x,y in zip(part2, offset))
print("Part 2\n", part2, sep="")
#07.07.40
