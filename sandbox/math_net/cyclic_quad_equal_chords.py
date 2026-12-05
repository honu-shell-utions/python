"""
Jim McCleery
December 5, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=chn_2023_5c51dc

Visual verification of MIT MathNet problem chn_2023_5c51dc:
Let ABCD be a cyclic quadrilateral with perpendicular diagonals AC and BD
intersecting at E. F is on side AD, ray FE meets the circumcircle at P,
Q is on segment PE such that PQ * PF = PE^2, and the line through Q
perpendicular to AD meets BC at R. Show that RP = RQ.
"""

# Import standard math functions and constants needed for geometry
from math import acos, pi, sin, sqrt, tan
# Import uniform to pick random decimal numbers within a range
from random import uniform

# Import Matplotlib's pyplot module (aliased as 'plt') for drawing shapes
import matplotlib.pyplot as plt
# Import NumPy (aliased as 'np') for fast array math and trigonometry
import numpy as np


# -----------------------------------------------------------------------------
def circumcircle(A, B, C):
    """
    Find the unique circle passing through three points.

    Parameters:
        A, B, C: three points written as (x, y) tuples

    Returns:
        (center, radius, True) where center is an (x, y) tuple.
        ((0, 0), 0, False) if the points lie in a straight line.
    """
    # Unpack the three (x, y) point tuples into individual coordinate variables
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    try:
        # Pre-calculate x^2 + y^2 for each point to simplify the determinant formulas
        s1 = x1**2 + y1**2
        s2 = x2**2 + y2**2
        s3 = x3**2 + y3**2

        # Compute determinants (M11, M12, M13) to solve the system of circle equations
        M11 = x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3
        M12 = s1 * y2 + s2 * y3 + s3 * y1 - s2 * y1 - s3 * y2 - s1 * y3
        M13 = s1 * x2 + s2 * x3 + s3 * x1 - s2 * x1 - s3 * x2 - s1 * x3

        # Calculate center coordinates (if points are collinear, M11 will be 0)
        center_x = 0.5 * M12 / M11
        center_y = -0.5 * M13 / M11
        center = (center_x, center_y)

        # Since all three points lie on the circle, the distance to A is the radius
        radius = distance(A, center)

        return center, radius, True

    # Catch ZeroDivisionError if the three points lie on a single straight line
    except (ValueError, ZeroDivisionError):
        return (0, 0), 0, False


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Return the straight-line distance between two points A and B.

    Parameters:
        A, B: points written as (x, y) tuples
    """
    # Unpack both point tuples into x and y variables
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def intersection_of_lines(line1, line2):
    """
    Find the intersection of two lines in slope-intercept form: y = m*x + b.

    Parameters:
        line1, line2: tuples written as (m, b) where m is slope and b is y-intercept

    Returns:
        (P, True) if the lines intersect, where P is an (x, y) tuple.
        ((0, 0), False) if the lines are parallel.
    """
    # Unpack slope (m) and y-intercept (b) for both lines
    m1, b1 = line1
    m2, b2 = line2

    # If the slopes are identical, the lines are parallel and never intersect
    if m1 == m2:
        return (0, 0), False

    # Set m1*x + b1 = m2*x + b2 and solve for x
    x = (b2 - b1) / (m1 - m2)
    # Plug x back into the first line's equation to find y
    y = m1 * x + b1

    return (x, y), True


# -----------------------------------------------------------------------------
def law_of_cosines(d1, d2, side):
    """
    Find an angle of a triangle using the Law of Cosines:
    side^2 = d1^2 + d2^2 - 2 * d1 * d2 * cos(angle)

    Returns:
        (angle, True) if successful (angle is in radians)
        (0, False) otherwise
    """
    try:
        # Rearrange the Law of Cosines to isolate cos(angle)
        cosine_value = (d1**2 + d2**2 - side**2) / (2 * d1 * d2)

        # Tiny rounding errors can produce values like 1.0000000000000002.
        # Clamp strictly between -1 and 1 so acos() won't crash.
        cosine_value = max(-1.0, min(1.0, cosine_value))

        # Inverse cosine converts the ratio back into an angle in radians
        angle = acos(cosine_value)

        return angle, True

    except (ValueError, ZeroDivisionError):
        return 0, False


# -----------------------------------------------------------------------------
def line_circle_intersection(C, radius, line):
    """
    Find the intersection points of a circle and a line.

    Parameters:
        C: circle center written as (x, y)
        radius: radius of the circle
        line: tuple (m, b) representing y = m*x + b

    Returns:
        (P1, P2, True) if intersections exist, where P1 and P2 are (x, y) tuples.
        ((0, 0), (0, 0), False) otherwise.
    """
    # Unpack circle center and line parameters
    center_x, center_y = C
    m, b = line

    # Substituting y = m*x + b into (x - center_x)^2 + (y - center_y)^2 = radius^2
    # yields a standard quadratic equation: A*x^2 + B*x + C_value = 0
    A = 1 + m**2
    B = -2 * center_x + 2 * m * b - 2 * m * center_y
    C_value = center_x**2 + b**2 - 2 * b * center_y + center_y**2 - radius**2

    # Solve the quadratic equation to get the two x-coordinates
    x1, x2, ok = quadratic_equation(A, B, C_value)

    # If ok is False, the line misses the circle completely
    if not ok:
        return (0, 0), (0, 0), False

    # Plug each x-coordinate back into y = m*x + b to find y
    y1 = m * x1 + b
    y2 = m * x2 + b

    return (x1, y1), (x2, y2), True


# -----------------------------------------------------------------------------
def line_intersection_from_points(A, B, C, D):
    """
    Find the intersection of two lines defined by pairs of points:
    Line 1 passes through A and B; Line 2 passes through C and D.

    Returns:
        (P, True) if the lines intersect, where P is an (x, y) tuple.
        ((0, 0), False) if the lines are parallel or vertical.
    """
    # Unpack all four (x, y) tuples
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C
    x4, y4 = D

    try:
        # Compute rise-over-run slope for each line
        slope1 = (y2 - y1) / (x2 - x1)
        slope2 = (y4 - y3) / (x4 - x3)

        # Solve for the x-coordinate where both point-slope equations meet
        x = (y1 - slope1 * x1 - y3 + slope2 * x3) / (slope2 - slope1)

        # Plug x into the first line's point-slope formula to get y
        y = y1 + slope1 * (x - x1)

        return (x, y), True

    # Triggered if either line is vertical (dx = 0) or parallel (slope2 == slope1)
    except ZeroDivisionError:
        return (0, 0), False


# -----------------------------------------------------------------------------
def plot_circle(C, radius, start=0, stop=2 * pi):
    """
    Plot the outline of a circle or circular arc using Matplotlib.

    Parameters:
        C: center written as (x, y)
        radius: radius of the circle
        start: starting angle in radians (defaults to 0)
        stop: ending angle in radians (defaults to 2*pi, a full circle)
    """
    # Unpack center coordinates
    center_x, center_y = C

    # Create 1,500 closely spaced angles so the plotted curve looks smooth
    angles = np.linspace(start, stop, 1500)

    # Convert polar coordinates (radius, angle) to Cartesian (x, y) arrays
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    # Plot the curve onto the current Matplotlib figure
    plt.plot(x_values, y_values, color="black", linewidth=1.2)


# -----------------------------------------------------------------------------
def plot_line(A, B, style="-", color="black"):
    """
    Plot a straight line segment between two points A and B.

    Parameters:
        A, B: endpoints written as (x, y) tuples
        style: Matplotlib line style (e.g., '-' for solid, '--' for dashed)
        color: line color
    """
    # Unpack both endpoints
    x1, y1 = A
    x2, y2 = B

    # plt.plot expects a list of x-values first, followed by a list of y-values
    plt.plot([x1, x2], [y1, y2], linestyle=style, color=color, linewidth=1.2)


# -----------------------------------------------------------------------------
def label_point(P, text, offset=(6, 6)):
    """
    Draw a small dot at point P and place a text label slightly offset from it.

    Parameters:
        P: point written as (x, y)
        text: string label to display (e.g., 'A')
        offset: (dx, dy) pixel offset so the letter doesn't overlap the lines
    """
    # Draw a small red dot at the exact vertex coordinate
    plt.plot(P[0], P[1], "o", color="crimson", markersize=4)

    # Annotate places text near (x, y) using screen-point offsets ('offset points')
    plt.annotate(
        text,
        xy=P,
        xytext=offset,
        textcoords="offset points",
        fontsize=11,
        fontweight="bold",
        fontstyle="italic",
        ha="center",
        va="center",
    )


# -----------------------------------------------------------------------------
def quadratic_equation(A, B, C):
    """
    Solve the quadratic equation: A*x^2 + B*x + C = 0

    Returns:
        (x1, x2, True) where x1 <= x2.
        (0, 0, False) if there are no real solutions.
    """
    try:
        # Compute the discriminant (the expression inside the square root)
        discriminant = B**2 - 4 * A * C

        # Raises ValueError if discriminant is negative (no real roots)
        square_root = sqrt(discriminant)

        # Calculate both roots using the quadratic formula
        x1 = (-B - square_root) / (2 * A)
        x2 = (-B + square_root) / (2 * A)

        # Ensure x1 is always the smaller (or equal) root using tuple swapping
        if x1 > x2:
            x1, x2 = x2, x1

        return x1, x2, True

    # Catch negative discriminant (ValueError) or A == 0 (ZeroDivisionError)
    except (ValueError, ZeroDivisionError):
        return 0, 0, False


# -----------------------------------------------------------------------------
def random_acute_triangle():
    """
    Return three (x, y) vertices of a random acute triangle with base on y = 0.
    """
    x = uniform(0.0, 1.0)
    min_y = sqrt(x * (1.0 - x))
    y = uniform(min_y, 1.0)

    # Re-sample if floating-point rounding lands directly on a boundary
    while not (0.0 < x < 1.0 and y * y > x * (1.0 - x)):
        x = uniform(0.0, 1.0)
        min_y = sqrt(x * (1.0 - x))
        y = uniform(min_y, 1.0)

    return (0.0, 0.0), (1.0, 0.0), (x, y)


# -----------------------------------------------------------------------------
# Main animation loop: generate and plot 100 random valid configurations
for _ in range(100):
    # Clear the previous drawing from the Matplotlib axes
    plt.cla()

    # 1. Start with an acute triangle ABC where B is at (0, 0) and C is at (1, 0)
    B, C, A = random_acute_triangle()

    # 2. Find the circumcircle passing through A, B, and C
    CC, CCr, _ = circumcircle(A, B, C)

    # Measure the three side lengths of triangle ABC
    BC = distance(B, C)
    AC = distance(A, C)
    AB = distance(A, B)

    # 3. Construct point D on the circle so diagonal BD is perpendicular to AC
    gamma, _ = law_of_cosines(BC, AC, AB)
    _, D, _ = line_circle_intersection(CC, CCr, (tan(pi / 2 - gamma), 0))

    # 4. Find E, the intersection of perpendicular diagonals AC and BD
    E, _ = line_intersection_from_points(A, C, B, D)

    # 5. Pick a random point F along side AD
    m_AD = (D[1] - A[1]) / (D[0] - A[0])
    x_F = uniform(A[0], D[0])
    y_F = A[1] + m_AD * (x_F - A[0])
    F = (x_F, y_F)

    # 6. Extend ray FE to intersect the circumcircle at point P (below BC)
    m_FE = (E[1] - F[1]) / (E[0] - F[0])
    b_FE = E[1] - m_FE * E[0]
    P1, P2, _ = line_circle_intersection(CC, CCr, (m_FE, b_FE))
    P = P2 if P1[1] > P2[1] else P1

    # 7. Find Q on segment PE such that PQ * PF = PE^2  =>  PQ = PE^2 / PF
    PF = distance(P, F)
    PE = distance(P, E)
    PQ = PE**2 / PF

    # Intersect a circle of radius PQ centered at P with line FE to locate Q
    Q1, Q2, _ = line_circle_intersection(P, PQ, (m_FE, b_FE))
    Q = Q1 if Q1[1] > Q2[1] else Q2

    # 8. Draw a line through Q perpendicular to AD (negative reciprocal slope)
    #    and intersect it with side BC to locate point R
    m_perp = -(D[0] - A[0]) / (D[1] - A[1])
    b_perp = Q[1] - m_perp * Q[0]
    m_BC = (C[1] - B[1]) / (C[0] - B[0])
    b_BC = B[1] - m_BC * B[0]
    R, _ = intersection_of_lines((m_perp, b_perp), (m_BC, b_BC))

    # --- Drawing Section ---
    # Draw the circumcircle
    plot_circle(CC, CCr)

    # Draw the four sides of cyclic quadrilateral ABCD
    plot_line(B, C)
    plot_line(C, D)
    plot_line(A, D)
    plot_line(A, B)

    # Draw the two perpendicular diagonals AC and BD
    plot_line(C, A)
    plot_line(B, D)

    # Draw segment FP (passing through E and Q) and segments QR and PR
    plot_line(F, P)
    plot_line(Q, R)
    plot_line(P, R)

    # Add vertex labels matching the problem diagram (with pixel offsets for clarity)
    label_point(A, "A", offset=(-10, 4))
    label_point(B, "B", offset=(-10, -8))
    label_point(C, "C", offset=(10, -8))
    label_point(D, "D", offset=(6, 10))
    label_point(E, "E", offset=(-11, 2))
    label_point(F, "F", offset=(3, -11))
    label_point(P, "P", offset=(-10, -8))
    label_point(Q, "Q", offset=(10, -2))
    label_point(R, "R", offset=(0, -12))

    # Verify numerically that RP == RQ and display both lengths in the title
    RP = distance(R, P)
    RQ = distance(R, Q)

    plt.title(f"RP = {RP:0.3f}, RQ = {RQ:0.3f}")
    plt.axis("equal")
    plt.axis("off")
    plt.pause(2)

plt.show()
