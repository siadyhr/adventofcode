import sys
import matplotlib.pyplot as plt

#06.26.00
part1 = 0
data = [line[:-1] for line in sys.stdin]

n = len(data)
for i, row in enumerate(data):
    for j, x in enumerate(row):
        if x != "#":
            continue
        for w in range(1, n-max(i, j)):
            if all(y == "#" for y in (
                row[j+w],
                data[i+w][j],
                data[i+w][j+w]
                    )
                   ):
                part1 += 1

#06.38
print("Part 1\n", part1, sep="")

part2 = 0
def square_indices(i, j, a, b):
    # Corners of a square starting in (i, j) with
    # "left" side (a, b)
    #               (i-b, j+a)
    # (i, j)
    #
    #
    #                   (i+a-b, j+a+b)
    #   (i+a, j+b)
    return (
            (i, j),
            (i+a, j+b),
            (i+a-b, j+a+b),
            (i-b, j+a),
        )
def not_oob(i, j):
    return all((0 <= i,j < n))

def get_all_vectors(i, j):
    for a in range(n-i):
        for b in range(1, n-j):
            yield (a, b)

part2_squares = []
for i, row in enumerate(data):
    print("%s/%s (%s%%)" % (i,n,100*i/n))
    for j, x in enumerate(row):
        if x != "#":
            continue
        for a,b in get_all_vectors(i, j):
            if all(
                    not_oob(q,p) and data[q][p] == "#"
                    for (q,p) in square_indices(i, j, a, b)
                    ):
                part2 += 1
                part2_squares.append(((i,j), (a,b)))

print("Part 2\n", part2, sep="")
#06.56.30

fig, ax = plt.subplots()
def plot(ax):
    # Plot "trees"
    for i, row in enumerate(data):
        for j, x in enumerate(row):
            if x == "#":
                ax.add_patch(plt.Rectangle((i+0.1,j+0.1), 0.8, 0.8, color="green"))
    # Plot squares
    for (i, j), (a, b) in part2_squares:
        for x,y in square_indices(i,j,a,b):
            ax.add_patch(plt.Rectangle((x+0.1,y+0.1), 0.8, 0.8, color="lightgreen"))
        ax.plot(*zip(*(
            (x+0.5, y+0.5) for x,y in square_indices(i, j, a, b) + ((i, j), )
            )),
                color="darkgreen")
    ax.set(xlim=(0, n), ylim=(0, n))
plot(ax)
plt.show()
