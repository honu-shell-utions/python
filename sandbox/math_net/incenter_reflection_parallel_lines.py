"""
Jim McCleery
December 1, 2026
Kailua-Kona, HI

Geometry Problem Reference:
https://mathnet.mit.edu/explorer.html?p=mng_2025_53613a
"""

# Import standard math functions and constants needed for geometry
from math import pi, sqrt
# Import uniform to generate random floating-point numbers within a range
from random import uniform
# Import NumPy (aliased as 'np') for fast array math and trigonometry
import numpy as np
# Import Matplotlib's pyplot module (aliased as 'plt') for drawing shapes
import matplotlib.pyplot as plt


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
        # Pre-calculate x^2 + y^2 for each point to simplify the determinant formulas
        s1 = x1**2 + y1**2
        s2 = x2**2 + y2**2
        s3 = x3**2 + y3**2

        # Compute determinants (M11, M12, M13) to solve the system of circle equations
        M11 = x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3
        M12 = s1 * y2 + s2 * y3 + s3 * y1 - s2 * y1 - s3 * y2 - s1 * y3
        M13 = s1 * x2 + s2 * x3 + s3 * x1 - s2 * x1 - s3 * x2 - s1 * x3

        # Calculate the center coordinates (if points are in a line, M11 will be 0)
        center_x = 0.5 * M12 / M11
        center_y = -0.5 * M13 / M11
        center = (center_x, center_y)

        # Since all three points lie on the circle, the distance to point A is the radius
        radius = distance(A, center)

        return center, radius, True

    # If the three points lie on a single straight line, M11 is 0 (ZeroDivisionError)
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
def incircle(A, B, C):
    """
    Find the incircle of a triangle (the largest circle that fits inside it,
    tangent to all three sides).

    Parameters:
        A, B, C: triangle vertices written as (x, y) tuples

    Returns:
        (center, radius) where center is the incenter of the triangle.
    """
    # Unpack the three vertex tuples
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    # Measure the three side lengths (side 'a' is opposite vertex A, etc.)
    a = distance(B, C)
    b = distance(A, C)
    c = distance(A, B)

    # Calculate the semiperimeter (half of the triangle's perimeter)
    s = (a + b + c) / 2

    # Use Heron's formula to calculate the triangle's area
    area = sqrt(s * (s - a) * (s - b) * (s - c))

    # Geometric identity: inradius equals area divided by semiperimeter
    radius = area / s

    # Compute the incenter as a weighted average of the vertices using side lengths
    center_x = (a * x1 + b * x2 + c * x3) / (a + b + c)
    center_y = (a * y1 + b * y2 + c * y3) / (a + b + c)

    return (center_x, center_y), radius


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
def line_from_points(P1, P2):
    """
    Calculate the slope (m) and y-intercept (b) for a line passing through P1 and P2.
    (Helper function added to avoid repeating the same math in the main loop.)
    """
    m = (P2[1] - P1[1]) / (P2[0] - P1[0])
    b = P1[1] - m * P1[0]
    return (m, b)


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
    center_x, center_y = C

    # Create 1,500 closely spaced angles so the plotted curve looks completely smooth
    angles = np.linspace(start, stop, 1500)

    # Convert polar coordinates (radius, angle) to Cartesian (x, y) arrays
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    # Plot the curve onto the current Matplotlib figure
    plt.plot(x_values, y_values, color="black", linewidth=1)


# -----------------------------------------------------------------------------
def plot_line(A, B, style="-", color="steelblue"):
    """
    Plot a straight line segment between two points.

    Parameters:
        A, B: endpoints written as (x, y) tuples
        style: line style (e.g., '-' for solid, '--' for dashed)
        color: color of the line
    """
    x1, y1 = A
    x2, y2 = B

    # plt.plot takes a list of all x-values first, followed by a list of all y-values
    plt.plot([x1, x2], [y1, y2], linestyle=style, color=color)


# -----------------------------------------------------------------------------
def label_point(P, text, offset_x=0.03, offset_y=0.03):
    """
    Draw a dot at point P and place a text label slightly offset from the dot
    so the text doesn't overlap the point itself.
    """
    plt.plot(P[0], P[1], "ko", markersize=4)  # 'ko' draws a small black circle dot
    plt.text(P[0] + offset_x, P[1] + offset_y, text, fontsize=11, fontweight="bold")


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
def random_acute_triangle():
    """
    Return three (x, y) vertices of a random acute triangle.
    Places two vertices at (0, 0) and (1, 0) on the x-axis, and picks a third
    point above the semicircle of diameter 1 so all angles remain under 90 degrees.
    """
    x = uniform(0.0, 1.0)
    min_y = sqrt(x * (1.0 - x))
    y = uniform(min_y, 1.0)

    # Re-roll if floating-point rounding lands right on an edge
    while not (0.0 < x < 1.0 and y * y > x * (1.0 - x)):
        x = uniform(0.0, 1.0)
        min_y = sqrt(x * (1.0 - x))
        y = uniform(min_y, 1.0)

    return (0.0, 0.0), (1.0, 0.0), (x, y)


# -----------------------------------------------------------------------------
# Main simulation loop: generate random triangles and verify that OI is parallel to BE
for _ in range(10**3):
    # Clear the previous drawing from the plot window
    plt.cla()

    # 1. Create triangle ABC where side AC lies flat along the x-axis from (0,0) to (1,0)
    A, C, B = random_acute_triangle()

    # 2. Find circumcircle ω (center O, radius r1) and incenter I
    O, r1, _ = circumcircle(A, B, C)
    I, _ = incircle(A, B, C)

    # 3. Reflect incenter I across side AC (which lies on the x-axis, so negate y)
    Ib = (I[0], -I[1])

    # Keep only configurations where Ib lies inside circumcircle ω for a clean diagram
    if distance(Ib, O) > r1:
        continue

    # 4. Line BI intersects circumcircle ω again at point M
    _, M, _ = line_circle_intersection(O, r1, line_from_points(B, I))

    # 5. Line M-Ib intersects circumcircle ω again at point D
    D, _, _ = line_circle_intersection(O, r1, line_from_points(M, Ib))

    # Filter the geometry so D falls cleanly on the lower-left arc of the circle
    if not (A[0] < D[0] < Ib[0]) or not (A[1] > D[1] > Ib[1]):
        continue

    # 6. Line DO (a diameter through center O) intersects ω again at point E
    _, E, _ = line_circle_intersection(O, r1, line_from_points(O, D))

    # 7. Calculate the slopes of lines OI and BE to verify they are equal (parallel)
    slope_OI = (O[1] - I[1]) / (O[0] - I[0])
    slope_BE = (B[1] - E[1]) / (B[0] - E[0])

    # 8. Draw the circumcircle, triangle, and construction lines
    plot_circle(O, r1)
    plot_line(A, B, color="black")
    plot_line(B, C, color="black")
    plot_line(A, C, color="black")
    plot_line(I, Ib, style=":", color="gray")
    plot_line(B, M, style="--", color="gray")
    plot_line(M, D, style="--", color="gray")
    plot_line(E, D, style="--", color="gray")

    # Highlight the two parallel lines OI and BE in red
    plot_line(I, O, style="-", color="crimson")
    plot_line(B, E, style="-", color="crimson")

    # 9. Add point markers and coordinate labels from the problem statement
    label_point(A, "A", offset_x=-0.06, offset_y=-0.04)
    label_point(C, "C", offset_x=0.03, offset_y=-0.04)
    label_point(B, "B", offset_x=0.02, offset_y=0.03)
    label_point(O, "O", offset_x=0.02, offset_y=0.02)
    label_point(I, "I", offset_x=0.02, offset_y=0.02)
    label_point(Ib, "$I_B$", offset_x=0.02, offset_y=-0.06)
    label_point(M, "M", offset_x=0.02, offset_y=-0.06)
    label_point(D, "D", offset_x=-0.07, offset_y=-0.04)
    label_point(E, "E", offset_x=0.03, offset_y=0.02)

    # Display the calculated slopes in the title to confirm OI // BE
    plt.title(f"Slope of OI = {slope_OI:0.4f}  |  Slope of BE = {slope_BE:0.4f}")
    plt.axis("equal")
    plt.axis("off")
    plt.pause(1)

plt.show()
