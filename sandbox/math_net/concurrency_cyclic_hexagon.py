"""
Jim McCleery
December 23, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=chn_2022_e0b481
"""

# Import only the standard math, NumPy, and Matplotlib tools we actually use
from math import pi, sqrt
import numpy as np
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Return the straight-line distance between two points A and B.

    Parameters:
        A, B: points written as (x, y) tuples or arrays
    """
    # Unpack both points into separate x and y variables
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def circumcircle(A, B, C):
    """
    Find the unique circle passing through three points A, B, and C.

    Returns:
        (center, radius, True) if successful, where center is an (x, y) tuple.
        ((0, 0), 0, False) if the points lie on a straight line.
    """
    # Unpack the three points into individual x and y coordinate variables
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    try:
        # Pre-calculate x^2 + y^2 for each point to keep the formulas cleaner
        s1 = x1**2 + y1**2
        s2 = x2**2 + y2**2
        s3 = x3**2 + y3**2

        # Compute determinants to solve the system of circle equations
        M11 = x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3
        M12 = s1 * y2 + s2 * y3 + s3 * y1 - s2 * y1 - s3 * y2 - s1 * y3
        M13 = s1 * x2 + s2 * x3 + s3 * x1 - s2 * x1 - s3 * x2 - s1 * x3

        # Calculate the (x, y) coordinates of the circle's center
        center_x = 0.5 * M12 / M11
        center_y = -0.5 * M13 / M11
        center = (center_x, center_y)

        # Since A lies on the circle, the distance from A to the center is the radius
        radius = distance(A, center)

        return center, radius, True

    # Catch ZeroDivisionError if the three points lie on a straight line (M11 == 0)
    except (ValueError, ZeroDivisionError):
        return (0, 0), 0, False


# -----------------------------------------------------------------------------
def line_intersection_from_points(A, B, C, D):
    """
    Find the intersection of two lines: one through A and B, another through C and D.

    Returns:
        (P, True) if the lines intersect, where P is an (x, y) tuple.
        ((0, 0), False) if the lines are parallel or vertical.
    """
    # Unpack all four points into x and y coordinates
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

        # Plug x back into the first line's equation to find y
        y = y1 + slope1 * (x - x1)

        return (x, y), True

    # Triggered if either line is vertical (dx = 0) or if the lines are parallel
    except ZeroDivisionError:
        return (0, 0), False


# -----------------------------------------------------------------------------
def random_hexagon(r=1, center=(0, 0), min_sep_deg=30):
    """
    Generate 6 random points on a circle to form a cyclic hexagon.

    Parameters:
        r: radius of the circle
        center: (x, y) center of the circle
        min_sep_deg: minimum angle (in degrees) between adjacent points
    """
    n = 6
    # Convert the minimum separation angle from degrees to radians
    min_sep = np.deg2rad(min_sep_deg)
    slack = 2 * np.pi - n * min_sep

    if slack < 0:
        raise ValueError(f"min_sep_deg cannot exceed {360 / n} degrees for {n} points.")

    # Add the minimum separation to 6 random gaps that sum to the remaining space
    gaps = min_sep + np.random.dirichlet(np.ones(n)) * slack

    # Pick a random starting angle, add the cumulative gaps, wrap around 2*pi, and sort
    start = np.random.uniform(0, 2 * np.pi)
    angles = np.sort((start + np.cumsum(gaps)) % (2 * np.pi))

    # Convert polar coordinates (radius, angle) to Cartesian (x, y) coordinates
    x = center[0] + r * np.cos(angles)
    y = center[1] + r * np.sin(angles)

    # Combine x and y arrays into a 6x2 array of (x, y) points
    return np.column_stack((x, y))


# -----------------------------------------------------------------------------
def plot_circle(C, radius, start=0, stop=2 * pi):
    """Plot the outline of a circle or circular arc."""
    center_x, center_y = C

    # Create 1,500 evenly spaced angles so the circle looks completely smooth
    angles = np.linspace(start, stop, 1500)

    # Calculate x and y coordinates for every point around the circle
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    plt.plot(x_values, y_values)


# -----------------------------------------------------------------------------
def plot_line(A, B):
    """Plot a straight line segment between two points A and B."""
    x1, y1 = A
    x2, y2 = B

    # plt.plot expects a list of x-values followed by a list of y-values
    plt.plot([x1, x2], [y1, y2])


# -----------------------------------------------------------------------------
def plot_label(point, name, offset=(5, 5)):
    """
    Plot a dot at a point and place a text label next to it.

    Parameters:
        point: (x, y) coordinates
        name: text string for the label (e.g., "A")
        offset: (x, y) shift in pixels so the label doesn't sit right on the dot
    """
    x, y = point
    plt.plot(x, y, "ko", markersize=4)  # 'ko' = black circle dot
    plt.annotate(
        name,
        (x, y),
        textcoords="offset points",
        xytext=offset,
        ha="center",
        fontsize=11,
        fontweight="bold",
    )


# -----------------------------------------------------------------------------
# Main loop: generate and plot 100 random examples of the geometry theorem
for _ in range(100):
    # Clear the previous drawing from the graph
    plt.cla()

    # Generate 6 random vertices A through F on a circle
    A, B, C, D, E, F = random_hexagon()

    # Find the circumcircle of the hexagon (any 3 vertices define the same circle)
    O, r, ok_O = circumcircle(A, B, C)

    # Find intersections of the extended sides: G (AB & DC) and H (AF & DE)
    G, ok_G = line_intersection_from_points(A, B, C, D)
    H, ok_H = line_intersection_from_points(A, F, E, D)

    # Skip this iteration if any lines were parallel or vertical
    if not (ok_O and ok_G and ok_H):
        continue

    # Find the circumcircles of triangles BCG (center M) and EFH (center N)
    M, Mr, ok_M = circumcircle(B, C, G)
    N, Nr, ok_N = circumcircle(E, F, H)

    # Find P, the intersection of diagonals BE and CF
    P, ok_P = line_intersection_from_points(C, F, E, B)

    # Skip if any circumcircle or intersection failed
    if not (ok_M and ok_N and ok_P):
        continue

    # Draw the three circles
    plot_circle(O, r)
    plot_circle(M, Mr)
    plot_circle(N, Nr)

    # Draw the extended sides, diagonals, and line MN
    plot_line(G, A)
    plot_line(D, G)
    plot_line(A, H)
    plot_line(D, H)
    plot_line(M, N)
    plot_line(C, F)
    plot_line(B, E)

    # Add labels matching the problem diagram (A–F, G, H, M, N, P)
    points_to_label = [
        (A, "A"),
        (B, "B"),
        (C, "C"),
        (D, "D"),
        (E, "E"),
        (F, "F"),
        (G, "G"),
        (H, "H"),
        (M, "M"),
        (N, "N"),
        (P, "P"),
    ]
    for point, name in points_to_label:
        plot_label(point, name)

    # Keep circles round instead of stretched, hide graph axes, and pause 1 second
    plt.axis("equal")
    plt.axis("off")
    plt.pause(1)

plt.show()
