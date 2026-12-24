# Jim McCleery
# December 24, 2026
# Kailua-Kona, HI
#
# https://mathnet.mit.edu/explorer.html?p=chn_2012_2fdbb5
#
# Problem:
# Let H be the orthocenter of an acute-angled triangle ABC with angle A > 60 deg.
# Let M and N be on sides AB and AC such that angle HMB = 60 deg = angle HNC.
# Let O be the circumcenter of triangle HMN, and let D be on the same side of BC
# as A such that triangle DBC is equilateral. Show that H, O, and D are collinear.

# --- Imports ---
# Standard math functions and constants for geometry calculations
from math import pi, sqrt, sin, cos, acos
# Random number generator for creating random triangles
from random import uniform
# NumPy for fast arrays and linear algebra (used to solve for the orthocenter)
import numpy as np
# Matplotlib for drawing points, lines, circles, and labels
import matplotlib.pyplot as plt


# --- Geometry Helper Functions ---
def distance(A, B):
    """
    Calculate the straight-line distance between two points A and B.
    Each point is an (x, y) tuple.
    """
    x1, y1 = A
    x2, y2 = B
    # Pythagorean theorem: sqrt((x1 - x2)^2 + (y1 - y2)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


def law_of_cosines(side1, side2, opposite_side):
    """
    Find the angle (in radians) opposite 'opposite_side' in a triangle
    using the Law of Cosines: c^2 = a^2 + b^2 - 2ab * cos(C).
    Returns (angle, True) on success, or (0, False) if the math fails.
    """
    try:
        cosine_value = (side1**2 + side2**2 - opposite_side**2) / (2 * side1 * side2)
        # Clamp the value between -1 and 1 to avoid rounding errors in acos()
        cosine_value = max(-1, min(1, cosine_value))
        return acos(cosine_value), True
    except (ValueError, ZeroDivisionError):
        return 0, False


def circumcircle(A, B, C):
    """
    Find the circle passing through three points A, B, and C.
    Returns (center, radius, True) if found, or ((0, 0), 0, False) if collinear.
    """
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    try:
        # Pre-calculate x^2 + y^2 for each point to simplify the determinant formulas
        s1 = x1**2 + y1**2
        s2 = x2**2 + y2**2
        s3 = x3**2 + y3**2

        # Determinants used to solve the system of circle equations
        M11 = x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3
        M12 = s1 * y2 + s2 * y3 + s3 * y1 - s2 * y1 - s3 * y2 - s1 * y3
        M13 = s1 * x2 + s2 * x3 + s3 * x1 - s2 * x1 - s3 * x2 - s1 * x3

        # Center coordinates of the circle
        center = (0.5 * M12 / M11, -0.5 * M13 / M11)
        # Radius is the distance from the center to any of the three points
        radius = distance(A, center)
        return center, radius, True

    except (ValueError, ZeroDivisionError):
        return (0, 0), 0, False


def line_intersection_from_points(A, B, C, D):
    """
    Find where line AB and line CD intersect using their slopes.
    Returns (point, True) if they intersect, or ((0, 0), False) if parallel/vertical.
    """
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C
    x4, y4 = D

    try:
        # Rise over run for each line
        slope1 = (y2 - y1) / (x2 - x1)
        slope2 = (y4 - y3) / (x4 - x3)

        # Solve for the x-coordinate where both lines meet
        x = (y1 - slope1 * x1 - y3 + slope2 * x3) / (slope2 - slope1)
        # Plug x back into the first line's equation to get y
        y = y1 + slope1 * (x - x1)
        return (x, y), True

    except ZeroDivisionError:
        return (0, 0), False


def orthocenter(A, B, C):
    """
    Find the orthocenter (where the three altitudes of a triangle meet).
    Solves a 2x2 system of linear equations using NumPy.
    """
    # Convert point tuples to NumPy arrays for vector math
    A = np.array(A, dtype=float)
    B = np.array(B, dtype=float)
    C = np.array(C, dtype=float)

    # An altitude from A is perpendicular to BC, so (H - A) dot (C - B) = 0
    # An altitude from B is perpendicular to AC, so (H - B) dot (C - A) = 0
    matrix = np.array([C - B, C - A])
    rhs = np.array([np.dot(C - B, A), np.dot(C - A, B)])

    H = np.linalg.solve(matrix, rhs)
    # Convert back to a regular Python (x, y) tuple
    return (float(H[0]), float(H[1]))


def random_acute_triangle():
    """
    Return three (x, y) vertices (B, C, A) of a random acute triangle.
    B is fixed at (0, 0) and C is fixed at (1, 0).
    """
    x = uniform(0.0, 1.0)
    # For angle A to be acute, point A must lie outside the circle with diameter BC
    min_y = sqrt(x * (1.0 - x))
    y = uniform(min_y, 1.0)

    # Re-roll if random floating-point math lands exactly on a boundary
    while not (0.0 < x < 1.0 and y * y > x * (1.0 - x)):
        x = uniform(0.0, 1.0)
        min_y = sqrt(x * (1.0 - x))
        y = uniform(min_y, 1.0)

    return (0.0, 0.0), (1.0, 0.0), (x, y)


# --- Plotting Helper Functions ---
def plot_circle(center, radius, start=0, stop=2 * pi):
    """Draw the outline of a circle (or arc) using Matplotlib."""
    cx, cy = center
    # Create 1,500 evenly spaced angles so the circle looks smooth
    angles = np.linspace(start, stop, 1500)
    x_values = radius * np.cos(angles) + cx
    y_values = radius * np.sin(angles) + cy
    plt.plot(x_values, y_values)


def plot_line(A, B):
    """Draw a straight line segment between points A and B."""
    x1, y1 = A
    x2, y2 = B
    plt.plot([x1, x2], [y1, y2])


def plot_point(A):
    """Draw a single point as a circular dot."""
    x, y = A
    plt.plot(x, y, "o")


def label_point(P, text, offset=(0, 0)):
    """
    Place a text label near point P.
    'offset' shifts the label by (dx, dy) screen points so it doesn't cover the dot.
    """
    plt.annotate(
        text,
        xy=P,
        xytext=offset,
        textcoords="offset points",
        fontsize=11,
        fontweight="bold",
        ha="center",
        va="center",
    )


# --- Main Simulation Loop ---
for _ in range(1000):
    # Clear the previous drawing from the plot
    plt.cla()

    # Step 1: Generate a random acute triangle ABC and compute its side lengths
    B, C, A = random_acute_triangle()
    AB = distance(A, B)
    AC = distance(A, C)
    BC = distance(B, C)

    # Step 2: Calculate the angles and skip if angle A is not greater than 60 degrees
    angle_A, _ = law_of_cosines(AB, AC, BC)
    if angle_A <= pi / 3:
        continue

    angle_B, _ = law_of_cosines(AB, BC, AC)
    angle_C = pi - angle_B - angle_A

    # Step 3: Place D so that triangle DBC is equilateral (same side of BC as A)
    D = (BC * cos(pi / 3), BC * sin(pi / 3))

    # Step 4: Find the orthocenter H of triangle ABC
    H = orthocenter(A, B, C)

    # Step 5: Construct point N on side AC such that angle HNC = 60 degrees (pi/3)
    theta_N = (2 * pi / 3) - angle_C
    H_temp_N = (H[0] + cos(theta_N), H[1] + sin(theta_N))
    N, _ = line_intersection_from_points(A, C, H, H_temp_N)

    # Ensure N lies inside the segment between A and the intersection Q of BD and AC
    Q, _ = line_intersection_from_points(B, D, A, C)
    if not (A[0] < N[0] < Q[0]):
        continue

    # Step 6: Construct point M on side AB such that angle HMB = 60 degrees (pi/3)
    theta_M = angle_B - (2 * pi / 3)
    H_temp_M = (H[0] + cos(theta_M), H[1] + sin(theta_M))
    M, _ = line_intersection_from_points(B, A, H, H_temp_M)

    # Step 7: Find the circumcircle (center O, radius r) of triangle HMN
    O, r, _ = circumcircle(H, M, N)

    # Step 8: Draw the circle, line segments, and key points
    plot_circle(O, r)

    for pt in (A, B, C, D, H, M, N, O):
        plot_point(pt)

    plot_line(H, D)
    plot_line(A, B)
    plot_line(B, C)
    plot_line(A, C)
    plot_line(D, C)
    plot_line(B, D)

    # Step 9: Add coordinate labels positioned to match the diagram
    label_point(A, "A", offset=(-8, 8))
    label_point(B, "B", offset=(-10, -10))
    label_point(C, "C", offset=(10, -10))
    label_point(D, "D", offset=(0, 12))
    label_point(H, "H", offset=(0, -12))
    label_point(M, "M", offset=(-12, 0))
    label_point(N, "N", offset=(10, 8))
    label_point(O, "O", offset=(12, 0))

    # Keep x and y scales equal so circles look round, and hide the axes
    plt.title('Points H, O, and D are collinear.')
    plt.axis("equal")
    plt.axis("off")
    plt.pause(1)

plt.show()
