import sys
import functools
import collections
import numpy as np
import matplotlib.pyplot as plt
import sympy

part1 = 0
locations = {}
raw_instructions = []
with open('07.in') as f:
    lines = f.readlines()
for line in lines:
    obj = line.split()[0]
    if "is at" in line:
        coord = tuple(map(int, line.split()[-1].split(",")))
        locations[obj] = ("exact", coord)
    elif "between" in line:
        locations[obj] = ("between", line.split()[3::2])
        A, B = locations[obj][1]
        # A - obj - B
    else:
        # from
        obj2 = line.split()[-1]
        coord = tuple(map(int, line.split()[2].split(",")))
        locations[obj] = ("from", (obj2, coord))

    raw_instructions.append((obj, locations[obj]))

@functools.cache
def get_ubi(label):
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

part1 = get_ubi("SHOVEL")
print("Part 1\n", part1, sep="")
#06.14.30

variables = set()
for obj, instruction in raw_instructions:
    variables.add(obj)
    if instruction[0] == "from":
        variables.add(instruction[1][0])
    elif instruction[0] == "between":
        variables |= set(instruction[1])
variable_ids = dict((y,x) for x,y in enumerate(variables))

# Solve Ax = b
A = np.zeros((2*len(raw_instructions), 2*len(variables)))
b = np.zeros(2*len(raw_instructions))

for i, (obj, instruction) in enumerate(raw_instructions):
    if instruction[0] == "exact":
        # 1*obj = instruction[1]
        A[2*i, 2*variable_ids[obj]] = 1
        A[2*i+1, 2*variable_ids[obj]+1] = 1

        b[2*i] = instruction[1][0]
        b[2*i+1] = instruction[1][1]
    elif instruction[0] == "from":
        # 1*obj = 1*obj2 + instruction[1]
        obj2 = instruction[1][0]
        A[2*i, 2*variable_ids[obj]] = 1
        A[2*i+1, 2*variable_ids[obj]+1] = 1
        A[2*i, 2*variable_ids[obj2]] = -1
        A[2*i+1, 2*variable_ids[obj2]+1] = -1

        b[2*i] = instruction[1][1][0]
        b[2*i+1] = instruction[1][1][1]
    elif instruction[0] == "between":
        # obj = (y + x)/2 <=>
        # 2*obj - x - y = 0
        x, y = instruction[1]
        A[2*i, 2*variable_ids[obj]] = 2
        A[2*i+1, 2*variable_ids[obj]+1] = 2

        A[2*i, 2*variable_ids[x]] = -1
        A[2*i+1, 2*variable_ids[x]+1] = -1

        A[2*i, 2*variable_ids[y]] = -1
        A[2*i+1, 2*variable_ids[y]+1] = -1

obj = "SHOVEL"
#obj = "X"

def rref_technique(A):
    def get_pivots(mat, i):
        tol = 1e-12
        out = None
        for j,x in enumerate(mat[:,i]):
            if abs(x) > tol:
                # Maybe there are multiple non-zero
                # entries in the column of variable i
                # above the pivot
                out = j
        return out

    print("Find RREF of A...")
    A = sympy.Matrix(A)
    Ab = sympy.Matrix(
            [[A, sympy.Matrix(b)]]
        )
    Ab_rref, _ = Ab.rref()
    pivots = (
            get_pivots(Ab_rref, 2*variable_ids[obj]),
            get_pivots(Ab_rref, 2*variable_ids[obj]+1),
            )
    print("RREF and pivots found!")

    fig, ax = plt.subplots()
    matshown = ax.matshow(np.abs(Ab_rref[:,:-1]).astype(float))
    ax.set_title("The matrix $(A | b)$ on RREF\n\
        %s corresponds to columns (%s, %s)"
        %
        (obj, *pivots)
    )
    fig.colorbar(matshown)

    out = []
    for pivot in pivots:
#        print(Ab_rref[pivot,:])
        out.append(Ab_rref[pivot,-1])
    out = ",".join(map(lambda x: str(round(x)), out))
    return out

def pseudoinv_technique(A):
    print("Find pseudoinverse...")
    Ainv = np.linalg.pinv(A)
    print("Pseudoinverse found!")
#    print("Existence? (Yes if 0)")
#    print(np.max(np.abs(A@ Ainv @ b - b)))
#    print("Uniqueness?")
#    print(np.max(np.abs(np.identity(max(np.shape(A))) - Ainv@A)))
    result = (Ainv @ b)[2*variable_ids[obj]:2*variable_ids[obj] + 2]
    out = ",".join(map(lambda x: str(round(x)), result))

    fig, ax = plt.subplots()
    matshown = ax.matshow(np.abs(np.identity(max(np.shape(A))) - Ainv@A))
    ax.set_title("The matrix $1 - A^+ A$\nShould be the $0$-matrix for all equations to have unique solutions")
    fig.colorbar(matshown)

    fig, ax = plt.subplots()
    ax.set_title("All the points")
    points = {}

    for var in variables:
        (x, y) = (Ainv @ b)[2*variable_ids[var]:2*variable_ids[var]+2]
        points[var] = (x, y)
        ax.annotate(
                var,
                (x,y)
                )
    ax.scatter(*zip(*(
            coord for name, coord in points.items()
            if locations.get(name, ["exact"])[0] == "exact"
        )
    ))
    ax.scatter(*zip(*(
            coord for name, coord in points.items()
            if locations.get(name, ["exact"])[0] != "exact"
        )
    ))
    for _, instruction in raw_instructions:
        if instruction[0] == "from":
            a = instruction[1][0]
            ax.annotate(
                "",
                (points[a][0] + instruction[1][1][0], points[a][1] + instruction[1][1][1]),
                points[a],
                arrowprops = {"arrowstyle" : "->", "color" : "blue"}
            )
        elif instruction[0] == "between":
            q, p = instruction[1]
            ax.annotate(
                "",
                points[q],
                points[p],
                arrowprops = {"arrowstyle" : "-", "color" : "orange"}
            )

    return out

#part2 = rref_technique(A)
#print("Part 2\n", part2, sep="")
part2 = pseudoinv_technique(A)
print("Part 2\n", part2, sep="")
#13.43

plt.show()
