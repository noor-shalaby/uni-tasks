from collections.abc import Sequence


def _edge_intersections_at_y(
    vertices: Sequence[tuple[float, float]], y: float
) -> list[float]:
  """Returns sorted x-intersections of polygon edges with horizontal line y."""
  xs: list[float] = []
  n = len(vertices)

  for i in range(n):
    x1, y1 = vertices[i]
    x2, y2 = vertices[(i + 1) % n]

    # Skip horizontal edges on the scanline
    if y1 == y2:
      continue

    # Half-open interval [min_y, max_y) avoids double-counting shared vertices
    y_min, y_max = min(y1, y2), max(y1, y2)
    if y_min <= y < y_max:
      t = (y - y1) / (y2 - y1)
      xs.append(x1 + t * (x2 - x1))

  xs.sort()
  return xs


def generate_convex_fill(
    vertices: Sequence[tuple[float, float]],
) -> tuple[list[tuple[int, int]], list[tuple[int, int, int]]]:
  """Computes filled (x, y) pixels and horizontal spans (y, x_start, x_end).

  Works cleanly for convex polygons given in clockwise or counter-clockwise
  order.
  """
  if len(vertices) < 3:
    raise ValueError("A polygon requires at least 3 vertices.")

  min_y = int(min(v[1] for v in vertices))
  max_y = int(max(v[1] for v in vertices))

  filled_pixels: list[tuple[int, int]] = []
  spans: list[tuple[int, int, int]] = []
  seen: set[tuple[int, int]] = set()

  for y in range(min_y, max_y + 1):
    # Sample at pixel center y + 0.5 for clean raster coverage
    intersects = _edge_intersections_at_y(vertices, y + 0.5)

    # Pair intersections (left -> right)
    for idx in range(0, len(intersects) - 1, 2):
      x_start = int(round(intersects[idx]))
      x_end = int(round(intersects[idx + 1]))

      if x_start > x_end:
        x_start, x_end = x_end, x_start

      spans.append((y, x_start, x_end))
      for x in range(x_start, x_end + 1):
        pt = (x, y)
        if pt not in seen:
          seen.add(pt)
          filled_pixels.append(pt)

  return filled_pixels, spans


if __name__ == "__main__":
  poly = [(2, 2), (9, 3), (11, 8), (5, 10), (1, 6)]
  pixels, scan_spans = generate_convex_fill(poly)
  print(f"Total filled pixels: {len(pixels)}")
  for row_y, x0, x1 in scan_spans:
    print(f"y={row_y:>2}: x in [{x0}, {x1}]")
