def hermite_basis(t: float) -> tuple[float, float, float, float]:
  """Returns (h00, h10, h01, h11) for parameter t in [0, 1]."""
  t2 = t * t
  t3 = t2 * t

  h00 = 2 * t3 - 3 * t2 + 1
  h10 = t3 - 2 * t2 + t
  h01 = -2 * t3 + 3 * t2
  h11 = t3 - t2
  return h00, h10, h01, h11


def evaluate_hermite_point(
    p0: tuple[float, float],
    p1: tuple[float, float],
    t0: tuple[float, float],
    t1: tuple[float, float],
    t: float,
) -> tuple[float, float]:
  """Evaluates a single (x, y) point on the Hermite curve at parameter t."""
  h00, h10, h01, h11 = hermite_basis(t)

  x = h00 * p0[0] + h10 * t0[0] + h01 * p1[0] + h11 * t1[0]
  y = h00 * p0[1] + h10 * t0[1] + h01 * p1[1] + h11 * t1[1]
  return (x, y)


def generate_hermite_curve(
    p0: tuple[float, float],
    p1: tuple[float, float],
    t0: tuple[float, float],
    t1: tuple[float, float],
    steps: int = 100,
) -> list[tuple[float, float]]:
  """Generates a list of (x, y) points sampled along the Hermite curve."""
  if steps < 1:
    raise ValueError("steps must be at least 1")

  points = []
  for i in range(steps + 1):
    t = i / steps
    points.append(evaluate_hermite_point(p0, p1, t0, t1, t))
  return points


if __name__ == "__main__":
  sample_pts = generate_hermite_curve(
      p0=(1, 1),
      p1=(9, 6),
      t0=(4, 8),
      t1=(5, -4),
      steps=10,
  )
  for idx, pt in enumerate(sample_pts):
    print(f"t={idx / 10:.1f} -> ({pt[0]:.2f}, {pt[1]:.2f})")
