import matplotlib.pyplot as plt

x1, y1, x2, y2 = 2, 2, 8, 6

dx = x2 - x1
dy = y2 - y1
d = 2 * dy - dx
y = y1

points = []
for x in range(x1, x2 + 1):
    points.append((x, y))
    if d >= 0:
        y += 1
        d += 2 * (dy - dx)
    else:
        d += 2 * dy

print(points)
# Output: [(2, 2), (3, 3), (4, 3), (5, 4), (6, 5), (7, 5), (8, 6)]

xs = [p[0] for p in points]
ys = [p[1] for p in points]

plt.plot([x1, x2], [y1, y2], "k", label="Straight Line")
plt.plot(xs, ys, "bo-", label="Bresenham Points")
plt.title("Line from (2, 2) to (8, 6) using Bresenham")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend()
plt.grid(True)
plt.show()
plt.savefig("bresenham_line.png")
