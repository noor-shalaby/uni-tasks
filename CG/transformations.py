from collections.abc import Sequence
import math

Point2D = tuple[float, float]
Matrix3x3 = list[list[float]]


def identity_matrix() -> Matrix3x3:
  """Returns a 3x3 identity matrix in homogeneous coordinates."""
  return [
      [1.0, 0.0, 0.0],
      [0.0, 1.0, 0.0],
      [0.0, 0.0, 1.0],
  ]


def translation_matrix(tx: float, ty: float) -> Matrix3x3:
  """Returns a 3x3 translation matrix shifting by (tx, ty)."""
  return [
      [1.0, 0.0, float(tx)],
      [0.0, 1.0, float(ty)],
      [0.0, 0.0, 1.0],
  ]


def rotation_matrix(angle_deg: float) -> Matrix3x3:
  """Returns a 3x3 counter-clockwise rotation matrix around the origin."""
  rad = math.radians(angle_deg)
  c = math.cos(rad)
  s = math.sin(rad)
  return [
      [c, -s, 0.0],
      [s, c, 0.0],
      [0.0, 0.0, 1.0],
  ]


def scaling_matrix(sx: float, sy: float) -> Matrix3x3:
  """Returns a 3x3 scaling matrix with factors (sx, sy)."""
  return [
      [float(sx), 0.0, 0.0],
      [0.0, float(sy), 0.0],
      [0.0, 0.0, 1.0],
  ]


def shear_matrix(shx: float = 0.0, shy: float = 0.0) -> Matrix3x3:
  """Returns a 3x3 shear matrix (x' = x + shx*y, y' = shy*x + y)."""
  return [
      [1.0, float(shx), 0.0],
      [float(shy), 1.0, 0.0],
      [0.0, 0.0, 1.0],
  ]


def multiply_matrices(a: Matrix3x3, b: Matrix3x3) -> Matrix3x3:
  """Multiplies two 3x3 matrices: A * B."""
  result = [[0.0] * 3 for _ in range(3)]
  for row in range(3):
    for col in range(3):
      result[row][col] = sum(a[row][k] * b[k][col] for k in range(3))
  return result


def combine_transforms(matrices: Sequence[Matrix3x3]) -> Matrix3x3:
  """Combines matrices in multiplication order M = M_n ... M_2 * M_1.

  Note: Earlier elements in `matrices` are applied first to a column point p
  via p' = M * p.
  """
  combined = identity_matrix()
  for mat in matrices:
    combined = multiply_matrices(mat, combined)
  return combined


def transform_point(point: Point2D, matrix: Matrix3x3) -> Point2D:
  """Applies a 3x3 homogeneous matrix to a 2D point (x, y)."""
  x, y = point
  xp = matrix[0][0] * x + matrix[0][1] * y + matrix[0][2]
  yp = matrix[1][0] * x + matrix[1][1] * y + matrix[1][2]
  w = matrix[2][0] * x + matrix[2][1] * y + matrix[2][2]
  if w != 0.0 and w != 1.0:
    xp /= w
    yp /= w
  return (xp, yp)


def transform_points(points: Sequence[Point2D], matrix: Matrix3x3) -> list[Point2D]:
  """Applies a 3x3 homogeneous matrix to a sequence of 2D points."""
  return [transform_point(pt, matrix) for pt in points]


if __name__ == "__main__":
  shape = [(1, 1), (4, 1), (1, 3)]
  # Scale first, then rotate 45 deg, then translate by (3, 2) -> M = T * R * S
  m = combine_transforms([
      scaling_matrix(1.5, 1.5),
      rotation_matrix(45.0),
      translation_matrix(3.0, 2.0),
  ])
  transformed = transform_points(shape, m)
  for orig, moved in zip(shape, transformed):
    print(f"{orig} -> ({moved[0]:.2f}, {moved[1]:.2f})")
