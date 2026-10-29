import matplotlib.pyplot as plt

x1, y1, x2, y2 = 2, 2, 8, 6

dx = x2 - x1
dy = y2 - y1
steps = dx
x_inc = 1
y_inc = dy / steps

x, y = x1, y1
points = []

for i in range(steps + 1):
    points.append((int(x + 0.5), int(y + 0.5)))
    x += x_inc
    y += y_inc

print(points)
# Output: [(2, 2), (3, 3), (4, 3), (5, 4), (6, 5), (7, 5), (8, 6)]

xs = [p[0] for p in points]
ys = [p[1] for p in points]

plt.plot([x1, x2], [y1, y2], "k", label="Straight Line")
plt.plot(xs, ys, "bo-", label="DDA Points")
plt.title("Line from (2, 2) to (8, 6) using DDA")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend()
plt.grid(True)
plt.show()
plt.savefig("dda_line.png")
