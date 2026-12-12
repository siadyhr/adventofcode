import sys
import functools
import collections
import heapq

rooms = {}
part1 = 0
mode = 0

def map_to_graph(table):
    def get_neighbours(table, pos):
        for dij in (
                (-1,0), (1, 0), (0,1), (0, -1)
                ):
            newpos = tuple(x+dx for x,dx in zip(pos, dij))
            if any(x < 0 for x in newpos):
                yield (newpos, "#")
            else:
                try:
                    yield (newpos, table[newpos[0]][newpos[1]])
                except IndexError:
                    yield (newpos, "#")
    graph = {}
    for i, row in enumerate(table):
        for j, x in enumerate(row):
            if x != ".":
                continue
            graph[(i, j)] = [
                    neighbour
                    for neighbour, neighbourval in get_neighbours(table, (i, j))
                    if neighbourval == "."
                ]
    return graph

for line in sys.stdin:
    if line[:4] == "Room":
        recursive_map = []
        mundane_map = []
        mode = 0
        room = line.split()[-1][1:-2]
        continue
    if line[:-1]:
        if mode == 1:
            recursive_map.append(line[:-1])
        elif mode == 2:
            mundane_map.append(line[:-1])
    else:
        if mode in (0,1,2):
            mode += 1
        if mode == 3:
            mode = 0
            rooms[room] = (recursive_map, mundane_map, map_to_graph(mundane_map))

def get_distances(graph, start):
    # Return new graph with out[(i, j)]
    # the minimal distance to start
    infty = int(1e9)
    out = {start : 0}
    to_visit = [(0, start)]
    heapq.heapify(to_visit)
#    print("To visit", to_visit)
    while to_visit:
        dist, pos = heapq.heappop(to_visit)
#        print("Current position %s (distance %s)" % (pos, dist))
        for neighbour in graph[pos]:
            if dist + 1 < out.get(neighbour, infty):
                out[neighbour] = dist + 1
                heapq.heappush(to_visit, (out[neighbour], neighbour))
        if dist == infty:
            break
    return out

def room_to_graph(room, width):
    midpoints = (
            (width//2, 0),
            (0, width//2),
            (width//2, width),
            (width, width//2)
        )
    graph = {}
    for entry, coord in zip("lurd", midpoints):
        distances = get_distances(room, coord)
        for exitpoint, exitcoord in zip("lurd", midpoints):
            if exitcoord in distances:
                graph[entry] = graph.get(entry, []) + [(exitpoint, distances[exitcoord])]
    return graph

print(room_to_graph(rooms["T"][2], len(rooms["T"][1])-1))
print("Part 1\n", part1, sep="")
#08.09.45

part2 = 0
print("Part 2\n", part2, sep="")
#06.25
