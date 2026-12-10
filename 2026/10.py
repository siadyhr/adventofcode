import sys
import functools
import collections
import heapq

#07.24
infty = int(1e9)
part1 = 0

def get_neighbours(board, pos, wall="#"):
    # Planket fra 9/12
    out = {}
    i, j = pos
    for i2, j2 in (
            (i,   j-1),
            (i-1, j),
            (i,   j+1),
            (i+1, j)
            ):
        if i2 < 0 or j2 < 0:
            out[(i2, j2)] = wall
            continue
        try:
            out[(i2, j2)] = board[i2][j2]
        except IndexError:
            out[(i2, j2)] = wall
    return out

def parse():
    boards = []
    raw_board = []
    def parse_board(board):
        # Given table, construct graph
        # and find shelters + robots
        graph = {}
        robots = []
        shelters = []
        for i, row in enumerate(board):
            for j, x in enumerate(row):
                # Special symbols
                if x == "@":
                    robots.append((i, j))
                elif x == "S":
                    shelters.append((i, j))
                # Free symbols
                if x in ".@S":
                    graph[(i, j)] = [
                            x
                            for x,y in get_neighbours(board, (i, j)).items()
                            if y in ".@S"
                        ]

        return {
                "graph" : graph,
                "robots" : robots,
                "shelters" : shelters,
                }
    for line in sys.stdin:
        if len(line) == 1:
            boards.append(parse_board(raw_board))
            raw_board = []
        else:
            raw_board.append(line[:-1])
    boards.append(parse_board(raw_board))
    return boards

def calculate_distances(graph, start):
    # Return new graph with out[(i, j)]
    # the minimal distance to start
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

def print_board(graph, blank="##"):
    imax = max(i for (i,j) in graph)
    jmax = max(j for (i,j) in graph)
    for i in range(imax+1):
        for j in range(jmax+1):
            print("%2s" % graph.get((i,j), blank), end="")
        print()

problems = parse()
part1 = 1
for i, problem in enumerate(problems):
    print("Problem %s" % i)
    minimal_shelters = set()
    problem_result = 0
    for robot in problem["robots"]:
        distances = calculate_distances(problem["graph"], robot)
        shelter_distances = [distances.get(shelter, infty) for shelter in problem["shelters"]]
        closest_shelter = min(enumerate(shelter_distances), key=lambda x: x[1])
        minimal_shelters.add(closest_shelter[0])
        problem_result += closest_shelter[1]
    print("Partial result:", problem_result)
    assert len(minimal_shelters) == len(problem["robots"])
    part1 *= problem_result

print("Part 1\n", part1, sep="")
#08.42.30

part2 = 0
print("Part 2\n", part2, sep="")

def calculate_multi_distance(graph, start, end):
    # Return new graph with out[(i, j)]
    # the minimal distance to start
    distances = {start : 0}
    to_visit = [(0, start)]
    heapq.heapify(to_visit)
#    print("To visit", to_visit)
    mindist = 0
    while to_visit:
        dist, multipos = heapq.heappop(to_visit)
        if dist > mindist:
            print(dist)
            mindist = dist
        if multipos == end:
            print("We are at the end at distance", dist)
            break
#        print("Current position %s (distance %s)" % (multipos, dist))

        for direction in (
                (-1, 0),
                (1, 0),
                (0, 1),
                (0, -1)
                ):
            # Find possible neighbours
            di, dj = direction
            new_multipos = tuple((i+di, j+dj) for i,j in multipos)
            if any(
                    new_pos in problem["graph"][pos]
                    for pos, new_pos in zip(multipos, new_multipos)
                    ):
                # At least one robot can move in this direction
                # so it is a valid neighbour in the multigraph
                # new_actual_multipos: only move the robots
                # that don't hit a wall
#                print("Some robot can move in this direction!" , direction)
                new_actual_multipos = tuple(
                        new_pos if new_pos in problem["graph"] else pos
                        for pos, new_pos in zip(multipos, new_multipos)
                        )
#                print("After broadcast instruction, the position will be")
#                print("\t", new_actual_multipos)

                if dist + 1 < distances.get(new_actual_multipos, infty):
                    distances[new_actual_multipos] = dist + 1
                    heapq.heappush(to_visit, (distances[new_actual_multipos], new_actual_multipos))
    return distances

part2 = 1
for problem_visitable, problem in zip(visitables, problems):
    start = tuple(problem["robots"])
    end = tuple(problem["shelters"])
    print("Start", start)
    print("End", end)
    distances = calculate_multi_distance(problem["graph"], start, end)
    print("Distance to multishelter", distances[end])
    part2 *= distances[end]

print("Part 2\n", part2)#, sep="")
#06.25
