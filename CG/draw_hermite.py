from hermite_curve import generate_hermite_curve
import matplotlib.pyplot as plt


def draw_hermite(ax, p0, p1, t0, t1, steps=100, show_samples=True):
  curve_points = generate_hermite_curve(p0, p1, t0, t1, steps=steps)
  xs = [pt[0] for pt in curve_points]
  ys = [pt[1] for pt in curve_points]

  # Plot the Hermite curve
  ax.plot(xs, ys, "-", color="#e63946", linewidth=2.2, label="Hermite curve")

  # Optional sample points along t
  if show_samples:
    sample_pts = generate_hermite_curve(p0, p1, t0, t1, steps=20)
    sxs = [pt[0] for pt in sample_pts]
    sys = [pt[1] for pt in sample_pts]
    ax.scatter(
        sxs, sys, color="#457b9d", s=18, zorder=3, label="Sampled points"
    )

  # Plot endpoints P0 and P1
  ax.scatter(
      [p0[0], p1[0]],
      [p0[1], p1[1]],
      color="black",
      s=55,
      zorder=4,
      label="Endpoints (P0, P1)",
  )
  ax.annotate(
      f"P0{p0}",
      p0,
      textcoords="offset points",
      xytext=(0, 10),
      ha="center",
      fontsize=8,
      fontweight="bold",
  )
  ax.annotate(
      f"P1{p1}",
      p1,
      textcoords="offset points",
      xytext=(0, 10),
      ha="center",
      fontsize=8,
      fontweight="bold",
  )

  # Plot tangent vectors T0 and T1 as arrows from P0 and P1
  ax.quiver(
      p0[0],
      p0[1],
      t0[0],
      t0[1],
      angles="xy",
      scale_units="xy",
      scale=1,
      color="#2a9d8f",
      width=0.006,
      label="Tangent vectors (T0, T1)",
  )
  ax.quiver(
      p1[0],
      p1[1],
      t1[0],
      t1[1],
      angles="xy",
      scale_units="xy",
      scale=1,
      color="#2a9d8f",
      width=0.006,
  )

  ax.annotate(
      f"T0{t0}",
      (p0[0] + t0[0], p0[1] + t0[1]),
      textcoords="offset points",
      xytext=(6, 6),
      fontsize=8,
      color="#1d3557",
  )
  ax.annotate(
      f"T1{t1}",
      (p1[0] + t1[0], p1[1] + t1[1]),
      textcoords="offset points",
      xytext=(6, 6),
      fontsize=8,
      color="#1d3557",
  )

  ax.set_aspect("equal", adjustable="datalim")
  ax.grid(True, linestyle=":", alpha=0.6)
  ax.set_xlabel("X-axis")
  ax.set_ylabel("Y-axis")
  ax.set_title("Cubic Hermite Curve", fontsize=11)
  ax.legend(loc="best", fontsize=8)


def main():
  p0 = (1, 1)
  p1 = (9, 6)
  t0 = (4, 7)
  t1 = (4, -5)

  fig, ax = plt.subplots(figsize=(8, 6))
  draw_hermite(ax, p0, p1, t0, t1, steps=150, show_samples=True)

  plt.tight_layout()
  plt.savefig("hermite_curve.png", dpi=150, bbox_inches="tight")
  print("Plot saved successfully as hermite_curve.png!")
  plt.show()


if __name__ == "__main__":
  main()
