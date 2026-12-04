"""
Jim McCleery
December 4, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=chn_2025_e11d17
"""

# Import standard math functions we need for geometry
from math import pi, sqrt, sin, cos, acos
# Import random number generator to create random test triangles and points
from random import uniform
# Import NumPy (aliased as 'np') for creating smooth arrays of angles for circles
import numpy as np
# Import Matplotlib's pyplot module (aliased as 'plt') for drawing the geometry
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
def circumcircle(A, B, C):
    """
    Find the unique circle passing through three points A, B, and C.
    When A, B, and C are the feet of the altitudes of a triangle, this
    produces the triangle's nine-point circle.

    Parameters:
        A, B, C: three points written as (x, y) tuples

    Returns:
        (center, radius, True) if the circle exists.
        ((0, 0), 0, False) if the three points lie on a straight line.
    """
    # Unpack the (x, y) tuples into separate coordinate variables
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    try:
        # Pre-calculate x^2 + y^2 for each point to keep the formulas clean
        s1 = x1**2 + y1**2
        s2 = x2**2 + y2**2
        s3 = x3**2 + y3**2

        # Compute determinants to solve the system of circle equations
        M11 = x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3
        M12 = s1 * y2 + s2 * y3 + s3 * y1 - s2 * y1 - s3 * y2 - s1 * y3
        M13 = s1 * x2 + s2 * x3 + s3 * x1 - s2 * x1 - s3 * x2 - s1 * x3

        # Calculate the center (x, y) of the circle
        center_x = 0.5 * M12 / M11
        center_y = -0.5 * M13 / M11
        center = (center_x, center_y)

        # Since point A lies on the circle, the distance from center to A is the radius
        radius = distance(A, center)

        return center, radius, True

    # If the three points are in a straight line, M11 is 0 and division fails
    except ZeroDivisionError:
        return (0, 0), 0, False


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Return the straight-line distance between two points A and B.

    Parameters:
        A, B: points written as (x, y) tuples
    """
    # Unpack the x and y values from each point tuple
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def law_of_cosines(d1, d2, side):
    """
    Find an angle (in radians) of a triangle using the Law of Cosines:
    side^2 = d1^2 + d2^2 - 2 * d1 * d2 * cos(angle)

    Parameters:
        d1, d2: lengths of the two sides forming the angle
        side: length of the side opposite the angle we want to find

    Returns:
        (angle_in_radians, True) if valid, or (0, False) if invalid.
    """
    try:
        # Rearrange the Law of Cosines to solve for cos(angle)
        cosine_value = (d1**2 + d2**2 - side**2) / (2 * d1 * d2)

        # Tiny computer rounding errors can produce values like 1.0000000000000002.
        # Clamp the value strictly between -1 and 1 so acos() won't crash.
        cosine_value = max(-1.0, min(1.0, cosine_value))

        # Inverse cosine converts the ratio back into an angle in radians
        return acos(cosine_value), True

    except (ValueError, ZeroDivisionError):
        return 0, False


# -----------------------------------------------------------------------------
def line_intersection_from_points(A, B, C, D):
    """
    Find the intersection point of Line 1 (passing through A and B)
    and Line 2 (passing through C and D).

    Uses determinants rather than slopes so vertical lines never cause
    a division-by-zero error.

    Returns:
        (P, True) where P is the (x, y) intersection point.
        ((0, 0), False) if the lines are parallel.
    """
    # Unpack all four points
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C
    x4, y4 = D

    # Compute the denominator (determinant of the two direction vectors)
    denom = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)

    # If denom is 0, the lines are parallel and do not intersect at a single point
    if abs(denom) < 1e-12:
        return (0, 0), False

    # Cramer's rule / determinant formula for line-line intersection
    det1 = x1 * y2 - y1 * x2
    det2 = x3 * y4 - y3 * x4

    px = (det1 * (x3 - x4) - (x1 - x2) * det2) / denom
    py = (det1 * (y3 - y4) - (y1 - y2) * det2) / denom

    return (px, py), True


# -----------------------------------------------------------------------------
def mid_point(A, B):
    """
    Return the midpoint halfway between two points A and B.
    """
    x1, y1 = A
    x2, y2 = B

    # Average the x-coordinates and average the y-coordinates
    return ((x1 + x2) / 2, (y1 + y2) / 2)


# -----------------------------------------------------------------------------
def plot_circle(C, radius, label=None):
    """
    Plot the outline of a full circle using Matplotlib.

    Parameters:
        C: center written as (x, y)
        radius: radius of the circle
        label: optional text label for a legend
    """
    center_x, center_y = C

    # Create 1,000 evenly spaced angles around the circle (0 to 2*pi radians)
    angles = np.linspace(0, 2 * pi, 1000)

    # Convert polar coordinates (radius, angle) to Cartesian (x, y) coordinates
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    plt.plot(x_values, y_values, linestyle="--", alpha=0.7, label=label)


# -----------------------------------------------------------------------------
def plot_line(A, B, style="-", color=None):
    """
    Plot a straight line segment between points A and B.
    """
    x1, y1 = A
    x2, y2 = B

    # plt.plot expects a list of x-values first, followed by a list of y-values
    plt.plot([x1, x2], [y1, y2], linestyle=style, color=color)


# -----------------------------------------------------------------------------
def plot_point(P, name, offset=(0.02, 0.02)):
    """
    Plot a single point as a dot and place its coordinate label next to it.

    Parameters:
        P: point written as (x, y)
        name: string label to display (e.g., "A", "H", "P")
        offset: (dx, dy) nudge so the text doesn't sit directly on top of the dot
    """
    x, y = P
    plt.plot(x, y, "o", markersize=5)

    # Place the text label slightly offset from the point's coordinates
    plt.text(x + offset[0], y + offset[1], name, fontsize=11, fontweight="bold")


# -----------------------------------------------------------------------------
def random_acute_triangle():
    """
    Generate three (x, y) vertices of a random acute triangle.
    Places two vertices at (0, 0) and (1, 0), and picks a third vertex (x, y)
    above the semicircle of diameter 1 so all three angles are less than 90 degrees.
    """
    x = uniform(0.1, 0.9)
    # y must be strictly greater than sqrt(x * (1 - x)) to keep the top angle acute
    min_y = sqrt(x * (1.0 - x))
    y = uniform(min_y + 0.05, 1.0)

    return (0.0, 0.0), (1.0, 0.0), (x, y)


# -----------------------------------------------------------------------------
# Main simulation loop: test 100 random triangles to verify that XH is
# always perpendicular to DM (meaning the product of their slopes is -1.000).
for _ in range(100):
    plt.cla()
    
    # 1. Create a random acute triangle ABC with base BC along the x-axis
    B, C, A = random_acute_triangle()

    # Measure side lengths and interior angles at B (beta) and C (gamma)
    AB = distance(A, B)
    BC = distance(B, C)
    AC = distance(A, C)
    beta, _ = law_of_cosines(AB, BC, AC)
    gamma, _ = law_of_cosines(BC, AC, AB)

    # 2. Find the feet of the three altitudes (A1 on BC, A2 on AC, A3 on AB)
    A1 = (A[0], 0.0)
    A2, _ = line_intersection_from_points(A, C, B, (cos(pi / 2 - gamma), sin(pi / 2 - gamma)))
    A3, _ = line_intersection_from_points(A, B, C, (C[0] + cos(pi / 2 + beta), sin(pi / 2 + beta)))

    # 3. Find the orthocenter H (where the altitudes meet)
    H, _ = line_intersection_from_points(C, A3, B, A2)

    # 4. Find the nine-point circle (circumcircle of the three altitude feet A1, A2, A3)
    N, r, _ = circumcircle(A1, A2, A3)

    # 5. Pick a random point P on the nine-point circle
    theta = uniform(0, 2 * pi)
    P = (N[0] + r * cos(theta), N[1] + r * sin(theta))

    # 6. Find Q: the line through P perpendicular to AP intersects BC (y = 0) at Q
    # Vector AP = (P_x - A_x, P_y - A_y). Rotating 90 degrees gives (-dy, dx).
    perp_AP = (-(P[1] - A[1]), P[0] - A[0])
    P_perp_point = (P[0] + perp_AP[0], P[1] + perp_AP[1])
    # Line BC lies along the x-axis from B=(0,0) to C=(1,0)
    Q, _ = line_intersection_from_points(P, P_perp_point, B, C)

    # 7. Find X: the line through A perpendicular to AQ intersects line PQ at X
    perp_AQ = (-(Q[1] - A[1]), Q[0] - A[0])
    A_prime = (A[0] + perp_AQ[0], A[1] + perp_AQ[1])
    X, _ = line_intersection_from_points(A, A_prime, Q, P)

    if distance(H,X) > 2 or distance(Q,A) > 2:
        continue

    # 8. Find D (midpoint of BC) and M (midpoint of AQ)
    D = mid_point(B, C)
    M = mid_point(A, Q)

    # 9. Calculate the slopes of segments XH and DM
    # Two lines are perpendicular if and only if slope1 * slope2 == -1
    m1 = (X[1] - H[1]) / (X[0] - H[0])
    m2 = (D[1] - M[1]) / (D[0] - M[0])

    # -------------------------------------------------------------------------
    # Draw triangle ABC
    plot_line(A, B, color="black")
    plot_line(B, C, color="black")
    plot_line(A, C, color="black")

    # Draw the nine-point circle
    plot_circle(N, r)

    # Draw altitudes to show how orthocenter H is formed
    plot_line(A, A1, style=":", color="gray")
    plot_line(B, A2, style=":", color="gray")

    # Draw problem construction lines
    plot_line(A, P, style="--", color="steelblue")
    plot_line(Q, X, style="--", color="steelblue")
    plot_line(A, Q, style="--", color="seagreen")
    plot_line(A, X, style="--", color="seagreen")

    # Draw the two target segments we are proving perpendicular (XH and DM)
    plot_line(H, X, style="-", color="crimson")
    plot_line(M, D, style="-", color="darkorange")

    # Plot and label all points named in the problem statement
    plot_point(A, "A", offset=(0.0, 0.03))
    plot_point(B, "B", offset=(-0.04, -0.04))
    plot_point(C, "C", offset=(0.02, -0.04))
    plot_point(H, "H", offset=(0.02, 0.01))
    plot_point(P, "P", offset=(0.02, 0.02))
    plot_point(Q, "Q", offset=(-0.02, -0.05))
    plot_point(X, "X", offset=(-0.04, 0.02))
    plot_point(D, "D", offset=(0.0, -0.05))
    plot_point(M, "M", offset=(0.02, 0.02))

    # Display the product of slopes in the title (should always be -1.000)
    plt.title(f"Product of the slopes of XH and DM = {m1 * m2:.3f}")
    plt.axis("equal")
    plt.axis("off")
    plt.pause(1)
plt.show()
