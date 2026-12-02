from collections.abc import Sequence
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from transformations import (
    Matrix3x3,
    Point2D,
    combine_transforms,
    rotation_matrix,
    scaling_matrix,
    shear_matrix,
    transform_points,
    translation_matrix,
)


def _closed_coords(pts: Sequence[Point2D]) -> tuple[list[float], list[float]]:
  xs = [p[0] for p in pts] + [pts[0][0]]
  ys = [p[1] for p in pts] + [pts[0][1]]
  return xs, ys


def draw_transform_panel(
    ax,
    original: Sequence[Point2D],
    transformed: Sequence[Point2D],
    title: str,
    accent_color: str,
) -> None:
  # Original polygon (dashed outline)
  ox, oy = _closed_coords(original)
  ax.plot(ox, oy, "--", color="#6c757d", linewidth=1.3, label="Original")
  ax.scatter(
      [p[0] for p in original],
      [p[1] for p in original],
      color="#6c757d",
      s=28,
      zorder=3,
  )

  # Transformed polygon (shaded + solid edge)
  ax.add_patch(
      Polygon(
          list(transformed),
          closed=True,
          facecolor=accent_color,
          edgecolor="#1d3557",
          linewidth=1.6,
          alpha=0.55,
          label="Transformed",
      )
  )
  tx = [p[0] for p in transformed]
  ty = [p[1] for p in transformed]
  ax.scatter(tx, ty, color="#1d3557", s=35, zorder=4)

  for idx, (x, y) in enumerate(transformed):
    ax.annotate(
        f"P{idx}'({x:.1f},{y:.1f})",
        (x, y),
        textcoords="offset points",
        xytext=(0, 7),
        ha="center",
        fontsize=7.5,
    )

  # Draw displacement arrows for each vertex
  for (x0, y0), (x1, y1) in zip(original, transformed):
    ax.annotate(
        "",
        xy=(x1, y1),
        xytext=(x0, y0),
        arrowprops=dict(
            arrowstyle="->",
            color="#e63946",
            lw=0.9,
            ls=":",
            shrinkA=2,
            shrinkB=2,
        ),
    )

  all_x = ox + tx + [0.0]
  all_y = oy + ty + [0.0]
  ax.set_xlim(min(all_x) - 1.5, max(all_x) + 1.5)
  ax.set_ylim(min(all_y) - 1.5, max(all_y) + 1.5)
  ax.axhline(0, color="black", linewidth=0.8, alpha=0.6)
  ax.axvline(0, color="black", linewidth=0.8, alpha=0.6)
  ax.set_aspect("equal")
  ax.grid(True, linestyle=":", alpha=0.6)
  ax.set_xlabel("X-axis")
  ax.set_ylabel("Y-axis")
  ax.set_title(title, fontsize=10)
  ax.legend(loc="best", fontsize=7.5)


def _apply(pts: Sequence[Point2D], mat: Matrix3x3) -> list[Point2D]:
  return transform_points(pts, mat)


def main() -> None:
  triangle: list[Point2D] = [(1, 1), (4, 1), (1, 3)]

  t_mat = translation_matrix(3.0, 2.0)
  r_mat = rotation_matrix(45.0)
  s_mat = scaling_matrix(1.5, 0.8)
  sh_mat = shear_matrix(shx=0.5, shy=0.0)

  # Order matters: Rotate then Translate (M = T * R) vs Translate then Rotate (M = R * T)
  rot_then_trans = combine_transforms([r_mat, t_mat])
  trans_then_rot = combine_transforms([t_mat, r_mat])

  fig, axes = plt.subplots(2, 3, figsize=(16, 10))

  draw_transform_panel(
      axes[0, 0],
      triangle,
      _apply(triangle, t_mat),
      "Translation (3, 2)",
      "#ff7f7f",
  )
  draw_transform_panel(
      axes[0, 1],
      triangle,
      _apply(triangle, r_mat),
      "Rotation (45° about origin)",
      "#90be6d",
  )
  draw_transform_panel(
      axes[0, 2],
      triangle,
      _apply(triangle, s_mat),
      "Scaling (sx=1.5, sy=0.8)",
      "#4ea8de",
  )
  draw_transform_panel(
      axes[1, 0],
      triangle,
      _apply(triangle, sh_mat),
      "Horizontal Shear (shx=0.5)",
      "#f9c74f",
  )
  draw_transform_panel(
      axes[1, 1],
      triangle,
      _apply(triangle, rot_then_trans),
      "Combined: Rotate 45° then Translate (T·R)",
      "#b57edc",
  )
  draw_transform_panel(
      axes[1, 2],
      triangle,
      _apply(triangle, trans_then_rot),
      "Combined: Translate then Rotate 45° (R·T)",
      "#f28482",
  )

  fig.suptitle("2D Affine Transformations & Order Comparison", fontsize=13)
  plt.tight_layout()
  plt.savefig("transformations.png", dpi=150, bbox_inches="tight")
  print("Plot saved successfully as transformations.png!")
  plt.show()


if __name__ == "__main__":
  main()
