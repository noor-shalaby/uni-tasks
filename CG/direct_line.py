import matplotlib.pyplot as plt

x1, y1, x2, y2 = 2, 2, 8, 6

dx = x2 - x1
dy = y2 - y1
m = dy / dx

points = []
for x in range(x1, x2 + 1):
    y = y1 + m * (x - x1)
    points.append((x, int(y + 0.5)))

print(points)
# Output: [(2, 2), (3, 3), (4, 3), (5, 4), (6, 5), (7, 5), (8, 6)]

xs = [p[0] for p in points]
ys = [p[1] for p in points]

plt.plot([x1, x2], [y1, y2], "k", label="Straight Line")
plt.plot(xs, ys, "bo-", label="Direct Method Points")
plt.title("Line from (2, 2) to (8, 6) using Direct Method")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend()
plt.grid(True)
plt.show()
plt.savefig("direct_line.png")
