"""
Jim McCleery
December 10, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=chn_2013_1b67b9
"""

# -----------------------------------------------------------------------------
# Import math functions and constants needed for geometry calculations
from math import pi, sqrt, sin, cos
# Import NumPy (aliased as 'np') for creating smooth arrays of angles
import numpy as np
# Import Matplotlib's pyplot module (aliased as 'plt') for drawing the diagram
import matplotlib.pyplot as plt
# Import uniform to generate random floating-point numbers within a range
from random import uniform


# -----------------------------------------------------------------------------
def circumcircle(A, B, C):
    """
    Find the unique circle passing through three points.

    Parameters:
        A, B, C: three points written as (x, y) tuples

    Returns:
        (center, radius, True) where center is an (x, y) tuple.
        If the points lie in a straight line: ((0, 0), 0, False)
    """
    # Unpack the three (x, y) point tuples into individual variables
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    try:
        # Pre-calculate x^2 + y^2 for each point to simplify the formulas below
        s1 = x1**2 + y1**2
        s2 = x2**2 + y2**2
        s3 = x3**2 + y3**2

        # Compute determinants to solve the system of circle equations
        M11 = x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3
        M12 = s1 * y2 + s2 * y3 + s3 * y1 - s2 * y1 - s3 * y2 - s1 * y3
        M13 = s1 * x2 + s2 * x3 + s3 * x1 - s2 * x1 - s3 * x2 - s1 * x3

        # Calculate the center coordinates of the circle
        center_x = 0.5 * M12 / M11
        center_y = -0.5 * M13 / M11
        center = (center_x, center_y)

        # Since all three points lie on the circle, the distance to point A is the radius
        radius = distance(A, center)

        return center, radius, True

    # Triggered if the three points lie on a single straight line (M11 == 0)
    except (ValueError, ZeroDivisionError):
        return (0, 0), 0, False


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Return the straight-line distance between two points.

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
    # Plug x back into the first line's equation to get y
    y = m1 * x + b1

    return (x, y), True


# -----------------------------------------------------------------------------
def line_circle_intersection(C, radius, A, B):
    """
    Find the two intersection points of a circle and a line passing through A and B.

    Parameters:
        C: circle center written as (x, y)
        radius: radius of the circle
        A, B: two points on the line, written as (x, y) tuples

    Returns:
        (P1, P2, True) if intersections exist, where P1 and P2 are (x, y) tuples.
        Otherwise: ((0, 0), (0, 0), False)
    """
    # Calculate slope (m) and y-intercept (b) of the line passing through A and B
    m = (B[1] - A[1]) / (B[0] - A[0])
    b = A[1] - m * A[0]

    # Unpack circle center coordinates
    center_x, center_y = C

    # Substituting y = m*x + b into (x - center_x)^2 + (y - center_y)^2 = radius^2
    # yields a standard quadratic equation: coef_A*x^2 + coef_B*x + coef_C = 0
    coef_A = 1 + m**2
    coef_B = -2 * center_x + 2 * m * b - 2 * m * center_y
    coef_C = center_x**2 + b**2 - 2 * b * center_y + center_y**2 - radius**2

    # Solve the quadratic equation to get the two x-coordinates
    x1, x2, ok = quadratic_equation(coef_A, coef_B, coef_C)

    # If ok is False, the line misses the circle completely
    if not ok:
        return (0, 0), (0, 0), False

    # Plug each x-coordinate back into the line equation y = m*x + b to find y
    y1 = m * x1 + b
    y2 = m * x2 + b

    return (x1, y1), (x2, y2), True


# -----------------------------------------------------------------------------
def mid_point(A, B):
    """
    Return the midpoint halfway between two points A and B.

    Parameters:
        A, B: points written as (x, y) tuples
    """
    # Unpack the coordinates of both points
    x1, y1 = A
    x2, y2 = B

    # Average the x-coordinates and average the y-coordinates
    return ((x1 + x2) / 2, (y1 + y2) / 2)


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
    plt.plot(x_values, y_values, color="black")


# -----------------------------------------------------------------------------
def plot_line(A, B, linestyle="-"):
    """
    Plot a straight line segment between two points.

    Parameters:
        A, B: endpoints written as (x, y) tuples
        linestyle: Matplotlib line style ('-' for solid, '--' for dashed)
    """
    # Unpack both endpoints
    x1, y1 = A
    x2, y2 = B

    # plt.plot takes a list of x-values first, followed by a list of y-values
    plt.plot([x1, x2], [y1, y2], linestyle=linestyle, color="black")


# -----------------------------------------------------------------------------
def quadratic_equation(A, B, C):
    """
    Solve the quadratic equation: A*x^2 + B*x + C = 0

    Returns:
        (x1, x2, True) where x1 <= x2.
        (0, 0, False) if there are no real solutions.
    """
    try:
        # Compute the discriminant (the part inside the square root)
        discriminant = B**2 - 4 * A * C

        # If discriminant is negative, sqrt() raises a ValueError (no real roots)
        square_root = sqrt(discriminant)

        # Calculate both roots using the quadratic formula
        x1 = (-B - square_root) / (2 * A)
        x2 = (-B + square_root) / (2 * A)

        # Ensure x1 is always the smaller (or equal) root
        if x1 > x2:
            x1, x2 = x2, x1

        return x1, x2, True

    # Catch negative discriminant (ValueError) or A == 0 (ZeroDivisionError)
    except (ValueError, ZeroDivisionError):
        return 0, 0, False


# -----------------------------------------------------------------------------
def add_label(point, text, offset=(0, 0)):
    """
    Place a text label near a point on the plot.

    Parameters:
        point: (x, y) coordinates where the label belongs
        text: string to display on the graph
        offset: (dx, dy) small shift so the text does not overlap the lines
    """
    # plt.annotate places text cleanly with a small offset measured in screen points
    plt.annotate(
        text,
        xy=point,
        xytext=offset,
        textcoords="offset points",
        fontsize=12,
        fontstyle="italic",
        ha="center",
        va="center",
    )


# -----------------------------------------------------------------------------
# Main animation loop: generates 150 random configurations of the geometry problem
for _ in range(150):
    # Clear the previous drawing from the Matplotlib window
    plt.cla()

    # Pick a random angle 'theta' (between 15 and 45 degrees) and distance 'd'
    theta = uniform(pi / 12, pi / 4)
    d = uniform(2, 5)

    # Construct points C, A, D so that A is the exact midpoint of segment CD
    C = (0, 0)
    A = (d * cos(theta), d * sin(theta))
    D = (2 * d * cos(theta), 2 * d * sin(theta))

    # Construct point B so that circle K1 (through A, B, C) and circle K2 (through A, B, D)
    # have different radii
    B = (d * cos(-theta), d * sin(-theta))

    # Find the centers (K1, K2) and radii (K1r, K2r) of the two circles
    K1, K1r, _ = circumcircle(A, B, C)
    K2, K2r, _ = circumcircle(A, B, D)

    # Extend line DB to find where it intersects circle K1 again at point E
    E, _, _ = line_circle_intersection(K1, K1r, D, B)

    # Skip configurations where E and B are too close together to read clearly
    if distance(E, B) < 0.5:
        continue

    # Extend line CB to find where it intersects circle K2 again at point F
    _, F, _ = line_circle_intersection(K2, K2r, C, B)

    # Find line l1: the perpendicular bisector of segment CD (passes through midpoint A)
    m1 = (D[1] - C[1]) / (D[0] - C[0])
    m1 = -1 / m1  # Perpendicular slope is the negative reciprocal
    b1 = A[1] - m1 * A[0]
    line1 = (m1, b1)

    # Find line l2: the perpendicular bisector of segment EF (passes through midpoint Q)
    Q = mid_point(E, F)
    m2 = (E[1] - F[1]) / (E[0] - F[0])
    m2 = -1 / m2  # Perpendicular slope is the negative reciprocal
    b2 = Q[1] - m2 * Q[0]
    line2 = (m2, b2)

    # Find P, the unique intersection point of perpendicular bisectors l1 and l2
    P, _ = intersection_of_lines(line1, line2)

    # Draw solid lines matching the reference diagram
    plot_line(A, D)
    plot_line(C, F)
    plot_line(D, E)
    plot_line(F, E)
    plot_line(A, F)
    plot_line(Q, P)
    plot_line(F, P)

    # Draw dashed lines
    plot_line(A, P, linestyle="--")
    plot_line(P, E, linestyle="--")
    plot_line(A, C, linestyle="--")

    # Draw both circles K1 and K2
    plot_circle(K1, K1r)
    plot_circle(K2, K2r)

    # Add labels for all points and circles based on the reference diagram
    add_label(A, "A", offset=(0, 12))
    add_label(B, "B", offset=(-6, -12))
    add_label(C, "C", offset=(-12, 0))
    add_label(D, "D", offset=(10, 10))
    add_label(E, "E", offset=(-10, -12))
    add_label(F, "F", offset=(10, -12))
    add_label(P, "P", offset=(0, -14))

    # Place labels K1 and K2 on the upper-left and upper-right edges of each circle
    K1_label_pos = (K1[0] + K1r * cos(3 * pi / 4), K1[1] + K1r * sin(3 * pi / 4))
    K2_label_pos = (K2[0] + K2r * cos(pi / 6), K2[1] + K2r * sin(pi / 6))
    add_label(K1_label_pos, "$K_1$", offset=(-12, 8))
    add_label(K2_label_pos, "$K_2$", offset=(14, 6))

    # Compute the three lengths to verify the Pythagorean theorem: AC^2 + PE^2 = AP^2
    AC = distance(A, C)
    PE = distance(P, E)
    AP = distance(A, P)

    # Display the numerical check in the title, keep axes proportional, and pause 3 seconds
    plt.title(f"AC^2 + PE^2 = {AC**2 + PE**2:0.3f}, AP^2 = {AP**2:0.3f}")
    plt.axis("equal")
    plt.axis("off")
    plt.pause(3)
plt.show()

