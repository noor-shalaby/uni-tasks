import matplotlib.pyplot as plt

rx, ry = 4, 3
xc, yc = 5, 5
rx2, ry2 = rx * rx, ry * ry
x, y = 0, ry
quadrant = []

# Region 1
p1 = ry2 - rx2 * ry + 0.25 * rx2
print("Region 1")
while 2 * ry2 * x < 2 * rx2 * y:
    quadrant.append((x, y))
    print("p1 =", p1, " plot", (x, y))
    x += 1
    if p1 < 0:
        p1 += 2 * ry2 * x + ry2
    else:
        y -= 1
        p1 += 2 * ry2 * x - 2 * rx2 * y + ry2

# Region 2
p2 = ry2 * (x + 0.5) ** 2 + rx2 * (y - 1) ** 2 - rx2 * ry2
print("Region 2")
while y >= 0:  # y >= 0 so the final point (rx, 0) is plotted
    quadrant.append((x, y))
    print("p2 =", p2, " plot", (x, y))
    y -= 1
    if p2 > 0:
        p2 += -2 * rx2 * y + rx2
    else:
        x += 1
        p2 += 2 * ry2 * x - 2 * rx2 * y + rx2

# 4-way symmetry + shift to center
points = set()
for (px, py) in quadrant:
    for a in (1, -1):
        for b in (1, -1):
            points.add((xc + a * px, yc + b * py))

print("Total plotted pixels:", len(points))

xs = [p[0] for p in points]
ys = [p[1] for p in points]

plt.figure(figsize=(6, 6))
plt.scatter(xs, ys, color="blue")
plt.title("Ellipse using Midpoint Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.gca().set_aspect('equal', adjustable='box')
plt.show()
plt.savefig("midpoint_ellipse.png")
