#08.00
import sys
import matplotlib.pyplot as plt
data = [tuple(map(int, line[:-1].split(","))) for line in sys.stdin]
areas = {
        (i, j) : (1 + abs(y2 - y1))*(1 + abs(x2 - x1))
        for i, (x1, y1) in enumerate(data)
        for j, (x2, y2) in enumerate(data[i+1:], i+1)
        }

print("Part 1")
print(max(areas.values())) # 08.05
def line_intersects_rectangle(a, b, p, q):
    # Does a-b intersect the interior of the rectangle pq?
    # - Either an endpoint of the line is in the interior
    # - or the line crosses the whole rectangle
    x1 = min(p[0], q[0])
    x2 = max(p[0], q[0])
    y1 = min(p[1], q[1])
    y2 = max(p[1], q[1])

    def point_in_interior(a, p, q):
        x1 = min(p[0], q[0])
        x2 = max(p[0], q[0])
        y1 = min(p[1], q[1])
        y2 = max(p[1], q[1])
        return x1 < a[0] < x2 and y1 < a[1] < y2

    # An endpoint in the interior?
    if point_in_interior(a, p, q) or point_in_interior(b, p, q):
#        print(a, "or", b, "is in the interior of", p, q)
        return True
    if a[0] != b[0]:
        # horizontal line
        if (
                (min(a[0], b[0]) <= x1 and max(a[0], b[0]) >= x2)
                and
                (y1 < a[1] < y2)
                ):
#            print(a, b, "crosses", p, q)
            return True
    else:
        # vertical line
        if (
                (min(a[1], b[1]) <= y1 and max(a[1], b[1]) >= y2)
                and
                (x1 < a[0] < x2)
                ):
#            print(a, b, "crosses", p, q)
            return True
    return False

def new_check(a, b, q, p):
    # Intersection check
    for start, end in zip(data, data[1:] + [data[0]]):
        if line_intersects_rectangle(start, end, q, p):
            return False
#    print("Intersection check ok")
    return True

fig, ax = plt.subplots()
ax.plot([x for x,_ in data + data[:1]], [y for _,y in data + data[:1]])
plt.plot()

for (i, j) in sorted(areas, key = lambda x : areas[x], reverse=True):
#    print("Trying", data[i], data[j], "with area", areas[(i, j)])
    # NB: The coordinates are given as (x, y)
    # with x = → and y = ↓ (that is, "y = -y")
    q = data[i]
    p = data[j]
    a = i
    b = j
#    print("Trying", a, b, q, p, "with area", areas[(i, j)])
    if new_check(a, b, q, p):
        print(i, j, q, p, areas[(i, j)], "did not fail")
        print(data[i])
        part2 = areas[(i, j)]
        break
print("Part 2:")
print(part2)
plt.show()
