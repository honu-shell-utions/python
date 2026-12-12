"""
Jim McCleery
December 12, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=chn_2008_3cc1f6
"""

# Import standard math functions needed for geometry calculations
from math import sqrt, sin, cos, atan
# Import random number generator to pick random positions for point E
from random import uniform
# Import Matplotlib's pyplot module (aliased as 'plt') for drawing the figure
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
def circle_circle_intersections(C0, r0, C1, r1):
    """
    Find the two intersection points of two circles.

    Parameters:
        C0: center of the first circle, written as (x, y)
        r0: radius of the first circle
        C1: center of the second circle, written as (x, y)
        r1: radius of the second circle

    Returns:
        (P1, P2, True) if intersections exist, where P1 and P2 are (x, y) tuples.
        ((0, 0), (0, 0), False) if the intersections cannot be found.
    """
    # Unpack each (x, y) tuple into separate variables for easier math
    x0, y0 = C0
    x1, y1 = C1

    # Use a try/except block to safely handle math errors (e.g., if circles don't touch)
    try:
        # Calculate straight-line distance between the two circle centers
        d = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)

        # Find distance from C0 to the midpoint between the two intersections
        a = (r0**2 - r1**2 + d**2) / (2 * d)

        # Find perpendicular distance from that midpoint to either intersection
        h = sqrt(r0**2 - a**2)

        # Find the exact (x2, y2) coordinates of that midpoint
        x2 = x0 + a * (x1 - x0) / d
        y2 = y0 + a * (y1 - y0) / d

        # Move perpendicular to the center-to-center line by distance 'h' to get both points
        P1 = (
            x2 + h * (y1 - y0) / d,
            y2 - h * (x1 - x0) / d,
        )
        P2 = (
            x2 - h * (y1 - y0) / d,
            y2 + h * (x1 - x0) / d,
        )

        return P1, P2, True

    # Catch square root of a negative number (ValueError) or division by zero (same centers)
    except (ValueError, ZeroDivisionError):
        return (0, 0), (0, 0), False


# -----------------------------------------------------------------------------
def circumcircle(A, B, C):
    """
    Find the unique circle passing through three points.

    Parameters:
        A, B, C: three points written as (x, y) tuples

    Returns:
        (center, radius, True) where center is an (x, y) tuple.
        If the circle cannot be found: ((0, 0), 0, False)
    """
    # Unpack the three (x, y) point tuples into individual coordinate variables
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    try:
        # Pre-calculate x^2 + y^2 for each point to simplify the determinant formulas below
        s1 = x1**2 + y1**2
        s2 = x2**2 + y2**2
        s3 = x3**2 + y3**2

        # Compute determinants (M11, M12, M13) to solve the system of circle equations
        M11 = x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3
        M12 = s1 * y2 + s2 * y3 + s3 * y1 - s2 * y1 - s3 * y2 - s1 * y3
        M13 = s1 * x2 + s2 * x3 + s3 * x1 - s2 * x1 - s3 * x2 - s1 * x3

        # Calculate the center coordinates (if points are in a straight line, M11 will be 0)
        center_x = 0.5 * M12 / M11
        center_y = -0.5 * M13 / M11
        center = (center_x, center_y)

        # Since all three points lie on the circle, the distance to point A is the radius
        radius = distance(A, center)

        return center, radius, True

    # If the three points lie on a single straight line, M11 is 0, triggering ZeroDivisionError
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
def line_circle_intersection(C, radius, line):
    """
    Find the intersection points of a circle and a line.

    Parameters:
        C: circle center written as (x, y)
        radius: radius of the circle
        line: tuple (m, b) representing y = m*x + b

    Returns:
        (P1, P2, True) if intersections exist, where P1 and P2 are (x, y) tuples.
        Otherwise: ((0, 0), (0, 0), False)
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

    # Plug each x-coordinate back into the line equation y = m*x + b to find y
    y1 = m * x1 + b
    y2 = m * x2 + b

    return (x1, y1), (x2, y2), True


# -----------------------------------------------------------------------------
def plot_label(point, text, offset=(0.15, 0.15)):
    """
    Place a text label near a given (x, y) coordinate on the plot.

    Parameters:
        point: (x, y) tuple of the point to label
        text: string label to display (e.g., 'A')
        offset: (dx, dy) tuple shifting the text slightly so it doesn't overlap lines
    """
    x, y = point
    dx, dy = offset
    plt.text(x + dx, y + dy, text, fontsize=11, fontweight="bold")


# -----------------------------------------------------------------------------
def plot_line(A, B, style="-"):
    """
    Plot a straight line segment between two points.

    Parameters:
        A, B: endpoints written as (x, y) tuples
        style: Matplotlib line style (e.g., '-' for solid, '--' for dashed)
    """
    # Unpack both endpoints
    x1, y1 = A
    x2, y2 = B

    # plt.plot takes a list of all x-values first, followed by a list of all y-values
    plt.plot([x1, x2], [y1, y2], style)


# -----------------------------------------------------------------------------
def plot_point(A):
    """
    Plot a single point as a circular dot on the graph.

    Parameters:
        A: point written as (x, y)
    """
    # Unpack the x and y coordinates
    x, y = A

    # The 'o' format string tells Matplotlib to draw a circle marker instead of a line
    plt.plot(x, y, "o")


# -----------------------------------------------------------------------------
def quadratic_equation(A, B, C):
    """
    Solve the quadratic equation: A*x^2 + B*x + C = 0

    Returns:
        (x1, x2, True) where x1 <= x2.
        (0, 0, False) if there are no real solutions.
    """
    try:
        # Compute the discriminant (the part inside the square root of the quadratic formula)
        discriminant = B**2 - 4 * A * C

        # If discriminant is negative, sqrt() will raise a ValueError (no real roots)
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


# =============================================================================
# Main Program: Simulate and plot the geometric proof
# =============================================================================

# Define the four vertices of kite ABCD so that AB = BC and AD = DC
A = (5, 6)
B = (0, 0)
C = (5, -6)
D = (8, 0)

# Calculate the angle of segment AB relative to the positive x-axis
theta = atan(6 / 5)

# Run 100 random trials with different positions for point E along segment AB
for _ in range(100):
    # Clear the previous frame before drawing the new one
    plt.cla()

    # Pick a random distance along segment AB and place point E there
    d = uniform(3, 7)
    E = (d * cos(theta), d * sin(theta))

    # Find the circumcircle passing through B, D, and E (center O, radius r)
    O, r, _ = circumcircle(B, D, E)

    # Find the slope (m) and y-intercept (b) of line AD
    m = (A[1] - D[1]) / (A[0] - D[0])
    b = A[1] - m * A[0]

    # Point F is where the circumcircle intersects segment AD
    F, _, _ = line_circle_intersection(O, r, (m, b))

    # Construct triangle DPE directly similar to isosceles triangle ADC
    AD = distance(A, D)
    ED = distance(E, D)
    AC = distance(A, C)
    PD = AD * ED / AC
    _, P, _ = circle_circle_intersections(D, PD, E, PD)

    # Construct triangle BQF directly similar to isosceles triangle ABC
    BF = distance(B, F)
    AB = distance(A, B)
    BQ = BF * AB / AC
    Q, _, _ = circle_circle_intersections(B, BQ, F, BQ)

    # Draw the outer kite ABCD and its main diagonal AC
    plot_line(A, B)
    plot_line(A, D)
    plot_line(C, D)
    plot_line(B, C)
    plot_line(A, C)

    # Draw the similar triangles DPE and BQF
    plot_line(D, P)
    plot_line(E, P)
    plot_line(E, D)
    plot_line(B, Q)
    plot_line(Q, F)
    plot_line(B, F)

    # Draw the dashed line passing through A, P, and Q to highlight collinearity
    plot_line(A, Q, style="--")

    # Plot dots on key points A, P, and Q
    plot_point(A)
    plot_point(P)
    plot_point(Q)

    # Add coordinate labels matching the problem diagram (with custom offsets for readability)
    plot_label(A, "A", offset=(-0.15, 0.35))
    plot_label(B, "B", offset=(-0.55, -0.15))
    plot_label(C, "C", offset=(-0.15, -0.65))
    plot_label(D, "D", offset=(0.25, -0.25))
    plot_label(E, "E", offset=(-0.55, 0.15))
    plot_label(F, "F", offset=(0.25, 0.15))
    plot_label(P, "P", offset=(-0.55, -0.15))
    plot_label(Q, "Q", offset=(-0.45, -0.55))

    # Verify collinearity numerically: if A, P, and Q lie on a line, AP + PQ equals AQ
    AP = distance(A, P)
    PQ = distance(P, Q)
    AQ = distance(A, Q)
    plt.title(f"AP + PQ = {AP + PQ:0.3f}, AQ = {AQ:0.3f}, hence A, P, and Q are collinear.")

    # Keep x and y scales equal so angles and circles aren't stretched, then hide axes
    plt.axis("equal")
    plt.axis("off")

    # Pause for 3 seconds so the viewer can inspect each random configuration
    plt.pause(3)

plt.show()
