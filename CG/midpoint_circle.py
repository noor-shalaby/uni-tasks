import matplotlib.pyplot as plt

r = 10
xc, yc = 100, 100
x, y = 0, r
p = 1 - r

first_octant = []
while x <= y:
    first_octant.append((x, y, p))
    x += 1
    if p < 0:
        p = p + 2 * x + 1
    else:
        y -= 1
        p = p + 2 * x + 1 - 2 * y

print("k p (x, y)")
for k, (px, py, pp) in enumerate(first_octant):
    print(k, pp, (px, py))

# 8-way symmetry + shift to center
points = set()
for (px, py, _) in first_octant:
    for sx, sy in [(px, py), (py, px)]:
        for a in (1, -1):
            for b in (1, -1):
                points.add((xc + a * sx, yc + b * sy))

print("Total plotted pixels:", len(points))

xs = [p[0] for p in points]
ys = [p[1] for p in points]

plt.figure(figsize=(6, 6))
plt.scatter(xs, ys, color="blue")
plt.title("Circle using Midpoint Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.gca().set_aspect('equal', adjustable='box')
plt.show()
plt.savefig("midpoint_circle.png")
