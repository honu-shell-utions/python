# =============================================================================
# Jim McCleery
# December 18, 2026
# Kailua-Kona, HI
#
# https://mathnet.mit.edu/explorer.html?p=chn_2002_e32bb6
# =============================================================================

# Import only the math functions and constants we actually need
from math import pi, sqrt, sin, cos, atan
# Import NumPy (shortened to 'np') for creating arrays of angles for the circle
import numpy as np
# Import Matplotlib's pyplot module (shortened to 'plt') for drawing the graph
import matplotlib.pyplot as plt
# Import uniform to generate random decimal numbers within a range
from random import uniform


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Calculate the straight-line distance between two points A and B.
    Each point is a tuple written as (x, y).
    """
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def circumcircle(A, B, C):
    """
    Find the unique circle passing through the three vertices A, B, and C.

    Returns:
        (center, radius, True) if the circle exists.
        ((0, 0), 0, False) if the three points lie on a straight line.
    """
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    try:
        # Pre-calculate x^2 + y^2 for each point to keep the formulas readable
        s1 = x1**2 + y1**2
        s2 = x2**2 + y2**2
        s3 = x3**2 + y3**2

        # Compute determinants to solve for the circle's center (O)
        M11 = x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3
        M12 = s1 * y2 + s2 * y3 + s3 * y1 - s2 * y1 - s3 * y2 - s1 * y3
        M13 = s1 * x2 + s2 * x3 + s3 * x1 - s2 * x1 - s3 * x2 - s1 * x3

        center_x = 0.5 * M12 / M11
        center_y = -0.5 * M13 / M11
        center = (center_x, center_y)

        # Since A lies on the circle, the distance from A to the center is the radius
        radius = distance(A, center)
        return center, radius, True

    except (ValueError, ZeroDivisionError):
        return (0, 0), 0, False


# -----------------------------------------------------------------------------
def line_intersection_from_points(A, B, C, D):
    """
    Find where the line through (A, B) intersects the line through (C, D).

    Returns:
        (point, True) if they intersect.
        ((0, 0), False) if the lines are parallel or vertical.
    """
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C
    x4, y4 = D

    try:
        # Calculate rise-over-run slope for each line
        slope1 = (y2 - y1) / (x2 - x1)
        slope2 = (y4 - y3) / (x4 - x3)

        # Solve for the x-coordinate where both lines meet
        x = (y1 - slope1 * x1 - y3 + slope2 * x3) / (slope2 - slope1)
        # Plug x back into the first line to get y
        y = y1 + slope1 * (x - x1)

        return (x, y), True

    except ZeroDivisionError:
        return (0, 0), False


# -----------------------------------------------------------------------------
def point_in_polygon(P, polygon):
    """
    Check if point P is inside a polygon using the ray-casting method.
    Imagine drawing a horizontal line to the right from P: if it crosses
    an odd number of edges, P is inside the polygon.
    """
    x, y = P
    num_vertices = len(polygon)
    inside = False

    # Start at the first corner of the polygon
    x1, y1 = polygon[0]

    for i in range(num_vertices + 1):
        # The modulo operator (%) wraps back to index 0 after the last vertex
        x2, y2 = polygon[i % num_vertices]

        if min(y1, y2) < y <= max(y1, y2) and x <= max(x1, x2):
            if y1 != y2:
                # Find the x-coordinate where the horizontal ray crosses this edge
                x_intersection = (y - y1) * (x2 - x1) / (y2 - y1) + x1
                if x1 == x2 or x <= x_intersection:
                    # Flip True <-> False each time the ray crosses an edge
                    inside = not inside

        # Move to the next edge
        x1, y1 = x2, y2

    return inside


# -----------------------------------------------------------------------------
def polygon_fill_coordinates(*vertices):
    """
    Convert a list of (x, y) corner points into separate x and y tuples
    with the first point repeated at the end so plt.fill() closes the shape.
    """
    x_coords = tuple(point[0] for point in vertices)
    y_coords = tuple(point[1] for point in vertices)

    # Repeat the starting point at the end to close the polygon
    x_coords += (x_coords[0],)
    y_coords += (y_coords[0],)

    return x_coords, y_coords


# -----------------------------------------------------------------------------
def random_acute_triangle():
    """
    Generate three (x, y) vertices for a random acute triangle with
    base along the x-axis from (0, 0) to (1, 0).
    """
    x = uniform(0.0, 1.0)
    min_y = sqrt(x * (1.0 - x))
    y = uniform(min_y, 1.0)

    # Retry if random rounding lands right on a boundary
    while not (0.0 < x < 1.0 and y * y > x * (1.0 - x)):
        x = uniform(0.0, 1.0)
        min_y = sqrt(x * (1.0 - x))
        y = uniform(min_y, 1.0)

    return (0.0, 0.0), (1.0, 0.0), (x, y)


# -----------------------------------------------------------------------------
def plot_circle(C, radius, start=0, stop=2 * pi):
    """Draw the outline of a circle centered at C with the given radius."""
    center_x, center_y = C

    # Create 1,500 evenly spaced angles so the circle looks smooth
    angles = np.linspace(start, stop, 1500)
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    plt.plot(x_values, y_values)


# -----------------------------------------------------------------------------
def plot_line(A, B):
    """Draw a straight line segment connecting points A and B."""
    plt.plot([A[0], B[0]], [A[1], B[1]])


# -----------------------------------------------------------------------------
def label_point(point, text, offset=(0, 0)):
    """
    Place a text label near a point on the plot.

    Parameters:
        point: (x, y) coordinates of the point
        text: label string (e.g., "A")
        offset: (dx, dy) nudge so the text does not sit directly on top of lines
    """
    plt.text(
        point[0] + offset[0],
        point[1] + offset[1],
        text,
        fontsize=12,
        fontweight="bold",
        ha="center",
        va="center",
    )


# -----------------------------------------------------------------------------
# Main animation loop: draw 100 random examples
for _ in range(100):
    # Clear the previous drawing before starting the next frame
    plt.cla()

    # Step 1: Create a random acute triangle ABC and find its circumcircle (O, r)
    B, C, A = random_acute_triangle()
    O, r, _ = circumcircle(A, B, C)

    # Step 2: Keep picking random points until P lands inside triangle AOB
    while True:
        P = (uniform(B[0], O[0]), uniform(B[1], A[1]))
        if point_in_polygon(P, [A, B, O]):
            break

    # Step 3: Find the perpendicular projections E (on AC), F (on AB), and D (on BC)
    theta_ac = atan(-(A[0] - C[0]) / (A[1] - C[1]))
    P_perp_ac = (P[0] + cos(theta_ac), P[1] + sin(theta_ac))
    E, _ = line_intersection_from_points(A, C, P, P_perp_ac)

    theta_ab = atan(-(A[0] - B[0]) / (A[1] - B[1]))
    P_perp_ab = (P[0] + cos(theta_ab), P[1] + sin(theta_ab))
    F, _ = line_intersection_from_points(A, B, P, P_perp_ab)

    # Since BC lies on the x-axis (y = 0), dropping straight down gives D
    D = (P[0], 0)

    # Step 4: Find vertex G to complete the parallelogram FDEG (using FE and FD)
    G = (D[0] + (E[0] - F[0]), D[1] + (E[1] - F[1]))

    # Step 5: Fill the parallelogram in red
    vertices = [D, G, E, F]
    plt.fill(
        *polygon_fill_coordinates(*vertices),
        color="red",
        edgecolor="red",
        linewidth=2,
    )

    # Step 6: Draw the triangle, circumcircle, and construction lines
    plot_line(D, G)
    plot_line(B, C)
    plot_line(A, C)
    plot_line(B, A)
    plot_circle(O, r)
    plot_line(A, O)
    plot_line(B, O)
    plot_line(C, O)
    plot_line(P, E)
    plot_line(P, F)
    plot_line(P, D)
    plot_line(E, F)
    plot_line(D, F)
    plot_line(G, E)

    # Step 7: Add coordinate labels matching the problem diagram
    label_point(A, "A", offset=(0, 0.05))
    label_point(B, "B", offset=(-0.05, -0.04))
    label_point(C, "C", offset=(0.05, -0.04))
    label_point(O, "O", offset=(0.04, -0.03))
    label_point(P, "P", offset=(-0.03, 0.03))
    label_point(D, "D", offset=(0, -0.05))
    label_point(E, "E", offset=(0.04, 0.03))
    label_point(F, "F", offset=(-0.04, 0.03))
    label_point(G, "G", offset=(0.04, -0.03))

    # Keep x and y scales equal so circles look round, and hide axis ticks
    plt.axis("equal")
    plt.axis("off")

    # Pause 1 second before drawing the next random triangle
    plt.pause(1)

# Keep the final plot window open when the loop finishes
plt.show()
