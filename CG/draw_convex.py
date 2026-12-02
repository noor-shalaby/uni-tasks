from collections.abc import Sequence
from convex_fill import generate_convex_fill
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle


def draw_convex_fill(
    ax, vertices: Sequence[tuple[float, float]], show_scanlines: bool = True
) -> None:
  filled_pixels, spans = generate_convex_fill(vertices)

  # Draw filled pixel squares
  for px, py in filled_pixels:
    ax.add_patch(
        Rectangle(
            (px - 0.5, py - 0.5),
            1,
            1,
            facecolor="#90be6d",
            edgecolor="#4d7c0f",
            linewidth=0.6,
            alpha=0.65,
        )
    )

  # Draw horizontal scanline spans
  if show_scanlines:
    for idx, (y, x_start, x_end) in enumerate(spans):
      ax.plot(
          [x_start, x_end],
          [y, y],
          "-",
          color="#1d3557",
          linewidth=1.1,
          alpha=0.75,
          label="Scanline spans" if idx == 0 else "",
      )

  # Draw polygon boundary
  ax.add_patch(
      Polygon(
          list(vertices),
          closed=True,
          fill=False,
          edgecolor="#e63946",
          linewidth=2.0,
          label="Convex polygon",
      )
  )

  # Plot and label vertices
  vx = [v[0] for v in vertices]
  vy = [v[1] for v in vertices]
  ax.scatter(vx, vy, color="black", s=45, zorder=5, label="Vertices")
  for i, (x, y) in enumerate(vertices):
    ax.annotate(
        f"V{i}({x},{y})",
        (x, y),
        textcoords="offset points",
        xytext=(0, 8),
        ha="center",
        fontsize=8,
        fontweight="bold",
    )

  all_x = list(vx) + [p[0] for p in filled_pixels]
  all_y = list(vy) + [p[1] for p in filled_pixels]

  ax.set_xlim(min(all_x) - 1.5, max(all_x) + 1.5)
  ax.set_ylim(min(all_y) - 1.5, max(all_y) + 1.5)
  ax.set_xticks(range(int(min(all_x)) - 1, int(max(all_x)) + 2))
  ax.set_yticks(range(int(min(all_y)) - 1, int(max(all_y)) + 2))
  ax.set_aspect("equal")
  ax.grid(True, linestyle=":", alpha=0.6)
  ax.set_xlabel("X-axis")
  ax.set_ylabel("Y-axis")
  ax.set_title("Convex Polygon Scanline Fill", fontsize=11)
  ax.legend(loc="best", fontsize=8)


def main() -> None:
  vertices = [(2, 2), (9, 3), (11, 8), (5, 10), (1, 6)]

  fig, ax = plt.subplots(figsize=(8, 7))
  draw_convex_fill(ax, vertices, show_scanlines=True)

  plt.tight_layout()
  plt.savefig("convex_fill.png", dpi=150, bbox_inches="tight")
  print("Plot saved successfully as convex_fill.png!")
  plt.show()


if __name__ == "__main__":
  main()
