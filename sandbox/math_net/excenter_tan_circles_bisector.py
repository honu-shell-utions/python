"""
Jim McCleery
December 16, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=chn_2013_62053d
"""

# Import standard math functions and constants needed for geometry
from math import acos, atan, cos, pi, sin, sqrt
# Import uniform to generate random floating-point numbers within a range
from random import uniform
# Import Matplotlib's pyplot module (aliased as 'plt') for drawing shapes
import matplotlib.pyplot as plt
# Import NumPy (aliased as 'np') for fast array math and trigonometry
import numpy as np


# -----------------------------------------------------------------------------
def circle_circle_intersections(C0, r0, C1, r1):
    """
    Find the intersection points of two circles.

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
        # (Will raise ValueError if circles are too far apart or one is inside the other)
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

        # Return both points along with True to indicate success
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

        # Group the center coordinates into a tuple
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
def law_of_cosines(d1, d2, side):
    """
    Find an angle of a triangle using the Law of Cosines: c^2 = a^2 + b^2 - 2ab*cos(C).
    The angle returned is opposite 'side'.

    Returns:
        (angle, True) if successful (angle is in radians)
        (0, False) otherwise
    """
    try:
        # Rearrange the Law of Cosines to isolate cos(angle)
        cosine_value = (d1**2 + d2**2 - side**2) / (2 * d1 * d2)

        # Tiny computer rounding errors can produce values like 1.0000000000000002.
        # Clamp the value strictly between -1 and 1 so acos() won't crash.
        cosine_value = max(-1, min(1, cosine_value))

        # Inverse cosine converts the ratio back into an angle in radians
        angle = acos(cosine_value)

        return angle, True

    # Catch invalid inputs (such as d1 or d2 being 0, or impossible side lengths)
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

    P1 = (x1, y1)
    P2 = (x2, y2)

    return P1, P2, True


# -----------------------------------------------------------------------------
def line_intersection_from_points(A, B, C, D):
    """
    Find the intersection of two lines defined by pairs of points.
    Line 1 passes through A and B; Line 2 passes through C and D.

    Parameters:
        A, B, C, D: points written as (x, y) tuples

    Returns:
        (P, True) if the lines intersect, where P is an (x, y) tuple.
        ((0, 0), False) if the intersection cannot be found.
    """
    # Unpack all four (x, y) tuples
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C
    x4, y4 = D

    try:
        # Compute rise-over-run slope for each line (fails if x2 == x1 or x4 == x3)
        slope1 = (y2 - y1) / (x2 - x1)
        slope2 = (y4 - y3) / (x4 - x3)

        # Solve for the x-coordinate where both point-slope equations meet
        x = (y1 - slope1 * x1 - y3 + slope2 * x3) / (slope2 - slope1)

        # Plug x into the first line's point-slope formula to get y
        y = y1 + slope1 * (x - x1)

        return (x, y), True

    # Triggered if either line is vertical (dx = 0) or if lines are parallel (slope2 == slope1)
    except ZeroDivisionError:
        return (0, 0), False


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

    # Create 1,500 closely spaced angles so the plotted curve looks completely smooth
    angles = np.linspace(start, stop, 1500)

    # Convert polar coordinates (radius, angle) to Cartesian (x, y) arrays
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    # Plot the curve onto the current Matplotlib figure
    plt.plot(x_values, y_values)


# -----------------------------------------------------------------------------
def plot_line(A, B):
    """
    Plot a straight line segment between two points.

    Parameters:
        A, B: endpoints written as (x, y) tuples
    """
    # Unpack both endpoints
    x1, y1 = A
    x2, y2 = B

    # plt.plot takes a list of all x-values first, followed by a list of all y-values
    plt.plot([x1, x2], [y1, y2])


# -----------------------------------------------------------------------------
def plot_point(A, label="", offset=(5, 5)):
    """
    Plot a single point as a circular dot and optionally place a text label next to it.

    Parameters:
        A: point written as (x, y)
        label: text string to display next to the dot
        offset: (dx, dy) shift in screen points so the text does not sit directly on the dot
    """
    # Unpack the x and y coordinates
    x, y = A

    # Draw a black circle marker ('ko') at (x, y)
    plt.plot(x, y, "ko", markersize=4)

    # Add a text label if one was provided
    if label:
        plt.annotate(
            label,
            xy=(x, y),
            xytext=offset,
            textcoords="offset points",
            fontsize=10,
            fontweight="bold",
        )


# -----------------------------------------------------------------------------
# Main loop: generate and plot 100 random geometric configurations for the problem
for _ in range(100):
    # 0. Clear the previous plot
    plt.cla()
    # 1. Set up the two externally tangent circles O1 and O2
    o1 = (0, 0)
    r1 = uniform(1, 5)
    r2 = uniform(r1, 10)
    o2 = (r1 + r2, 0)  # Centers are separated by r1 + r2 so the circles touch at one point

    # 2. Place key points on circle O1
    C = (-r1, 0)  # Leftmost point of circle O1
    T = (r1, 0)   # Point of tangency where circles O1 and O2 meet
    theta = uniform(pi, 3 * pi / 2)  # Random angle in the lower-left quadrant
    D = (r1 * cos(theta), r1 * sin(theta))  # Point D on the lower-left arc of O1

    # 3. Find tangent point F on circle O2 from external point C
    # Use the Pythagorean theorem (d1^2 - d2^2 = d3^2) to find the tangent length from C to O2
    d1 = 2 * r1 + r2
    d2 = r2
    d3 = sqrt(d1**2 - d2**2)
    F, _, _ = circle_circle_intersections(o2, r2, C, d3)

    # 4. Find tangent point E on circle O2 from external point D
    d1 = distance(D, o2)
    d2 = r2
    d3 = sqrt(d1**2 - d2**2)
    _, E, _ = circle_circle_intersections(o2, r2, D, d3)

    # 5. Find point A where line DE intersects circle O1 a second time
    m = (D[1] - E[1]) / (D[0] - E[0])  # Slope of line DE
    b = D[1] - m * D[0]                # y-intercept of line DE
    _, A, _ = line_circle_intersection(o1, r1, (m, b))

    # 6. Find point B where line CF intersects circle O1 a second time
    m = (F[1] - C[1]) / (F[0] - C[0])
    b = F[1] - m * F[0]
    _, B, _ = line_circle_intersection(o1, r1, (m, b))

    # 7. Find point M where line FT intersects circle O1 a second time
    m = (F[1] - T[1]) / (F[0] - T[0])
    b = F[1] - m * F[0]
    M, _, _ = line_circle_intersection(o1, r1, (m, b))

    # 8. Bisect angle ABF and find where the angle bisector meets line EF at point N
    AB = distance(A, B)
    BF = distance(B, F)
    AF = distance(A, F)
    ABF, _ = law_of_cosines(AB, BF, AF)  # Angle at vertex B in triangle ABF
    BFN = ABF / 2                        # Half-angle for the bisector

    # Compute the direction angle of ray BF, rotate by half-angle BFN, and create helper point B_prime
    theta_bf = atan((F[1] - B[1]) / (F[0] - B[0]))
    alpha = theta_bf - BFN
    B_prime = (B[0] + cos(alpha), B[1] + sin(alpha))
    N, _ = line_intersection_from_points(B_prime, B, F, E)

    # 9. Construct the circumcircle (center o3, radius r3) passing through B, C, and N
    o3, r3, _ = circumcircle(B, C, N)

    # 10. Draw all line segments
    plot_line(B, N)
    plot_line(A, B)
    plot_line(D, E)
    plot_line(C, F)
    plot_line(E, F)
    plot_line(C, D)
    plot_line(N, C)
    plot_line(M, F)

    # 11. Draw the three circles (O1, O2, and the circumcircle O3)
    plot_circle(o1, r1)
    plot_circle(o2, r2)
    plot_circle(o3, r3)

    # 12. Plot and label all points from the diagram
    plot_point(o1, "O1", offset=(-14, -12))
    plot_point(o2, "O2", offset=(5, -12))
    plot_point(o3, "O3", offset=(5, 5))
    plot_point(A, "A", offset=(5, 5))
    plot_point(B, "B", offset=(-4, 7))
    plot_point(C, "C", offset=(-14, -3))
    plot_point(D, "D", offset=(-14, -10))
    plot_point(E, "E", offset=(5, -12))
    plot_point(F, "F", offset=(2, 7))
    plot_point(M, "M", offset=(-12, 6))
    plot_point(N, "N", offset=(5, 5))
    plot_point(T, "T", offset=(4, -12))

    # 13. Measure distance between O3 and M (always 0 because O3 and M coincide!) and show figure
    d = distance(o3, M)
    plt.title(f"The distance from the center of O3 and the point M is {d:0.3f}.")
    plt.axis("equal")
    plt.axis("off")
    plt.pause(3)
plt.show()
