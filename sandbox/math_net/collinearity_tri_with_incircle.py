"""
Jim McCleery
December 14, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=chn_2008_4d2a04

Problem Statement:
As shown in the figure, BC and AC are tangent to the inscribed circle I of
triangle ABC at M and N. E and F are the midpoints of AB and AC, respectively.
EF intersects BI at D. Prove that M, N, and D are collinear.
"""

# Import standard math functions and constants needed for geometry
from math import pi, sqrt
# Import uniform to generate random floating-point numbers within a range
from random import uniform
# Import Matplotlib's pyplot module (aliased as 'plt') for drawing shapes
import matplotlib.pyplot as plt
# Import NumPy (aliased as 'np') for array math and trigonometry
import numpy as np


# -----------------------------------------------------------------------------
def distance(point_a, point_b):
    """
    Return the straight-line distance between two points.

    Parameters:
        point_a, point_b: points written as (x, y) tuples
    """
    # Unpack both point tuples into separate x and y variables
    x1, y1 = point_a
    x2, y2 = point_b

    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def incircle(vertex_a, vertex_b, vertex_c):
    """
    Find the incircle of a triangle (the largest circle that fits inside it,
    tangent to all three sides).

    Parameters:
        vertex_a, vertex_b, vertex_c: triangle vertices written as (x, y) tuples

    Returns:
        (center, radius) where center is the incenter (x, y) of the triangle.
    """
    # Unpack the three vertex tuples
    x1, y1 = vertex_a
    x2, y2 = vertex_b
    x3, y3 = vertex_c

    # Measure the three side lengths (side 'a' is opposite vertex_a, etc.)
    side_a = distance(vertex_b, vertex_c)
    side_b = distance(vertex_a, vertex_c)
    side_c = distance(vertex_a, vertex_b)

    # Calculate the semiperimeter (half of the triangle's perimeter)
    semiperimeter = (side_a + side_b + side_c) / 2

    # Use Heron's formula to calculate the triangle's area
    area = sqrt(
        semiperimeter
        * (semiperimeter - side_a)
        * (semiperimeter - side_b)
        * (semiperimeter - side_c)
    )

    # Geometric identity: inradius equals area divided by semiperimeter
    radius = area / semiperimeter

    # Compute the incenter as a weighted average of the vertices using side lengths
    perimeter = side_a + side_b + side_c
    center_x = (side_a * x1 + side_b * x2 + side_c * x3) / perimeter
    center_y = (side_a * y1 + side_b * y2 + side_c * y3) / perimeter

    return (center_x, center_y), radius


# -----------------------------------------------------------------------------
def line_circle_intersection(center, radius, line):
    """
    Find the intersection points of a circle and a line.

    Parameters:
        center: circle center written as (x, y)
        radius: radius of the circle
        line: tuple (m, b) representing y = m*x + b

    Returns:
        (P1, P2, True) if intersections exist, where P1 and P2 are (x, y) tuples.
        ((0, 0), (0, 0), False) if no real intersections exist.
    """
    # Unpack circle center and line parameters
    center_x, center_y = center
    slope, y_intercept = line

    # Substituting y = m*x + b into (x - center_x)^2 + (y - center_y)^2 = radius^2
    # yields a standard quadratic equation: A*x^2 + B*x + C = 0
    coef_a = 1 + slope**2
    coef_b = -2 * center_x + 2 * slope * y_intercept - 2 * slope * center_y
    coef_c = (
        center_x**2
        + y_intercept**2
        - 2 * y_intercept * center_y
        + center_y**2
        - radius**2
    )

    # Solve the quadratic equation to get the two x-coordinates
    x1, x2, found = quadratic_equation(coef_a, coef_b, coef_c)

    # If found is False, the line misses the circle completely
    if not found:
        return (0, 0), (0, 0), False

    # Plug each x-coordinate back into y = m*x + b to find the y-coordinates
    y1 = slope * x1 + y_intercept
    y2 = slope * x2 + y_intercept

    return (x1, y1), (x2, y2), True


# -----------------------------------------------------------------------------
def line_intersection_from_points(point_a, point_b, point_c, point_d):
    """
    Find the intersection of two lines defined by pairs of points.
    Line 1 passes through point_a and point_b; Line 2 passes through point_c and point_d.

    Returns:
        (P, True) if the lines intersect, where P is an (x, y) tuple.
        ((0, 0), False) if the lines are parallel or vertical.
    """
    # Unpack all four (x, y) tuples
    x1, y1 = point_a
    x2, y2 = point_b
    x3, y3 = point_c
    x4, y4 = point_d

    try:
        # Compute rise-over-run slope for each line
        slope1 = (y2 - y1) / (x2 - x1)
        slope2 = (y4 - y3) / (x4 - x3)

        # Solve for the x-coordinate where both point-slope equations meet
        x_int = (y1 - slope1 * x1 - y3 + slope2 * x3) / (slope2 - slope1)

        # Plug x_int into the first line's point-slope formula to get y
        y_int = y1 + slope1 * (x_int - x1)

        return (x_int, y_int), True

    # Triggered if either line is vertical (dx = 0) or if lines are parallel
    except ZeroDivisionError:
        return (0, 0), False


# -----------------------------------------------------------------------------
def mid_point(point_a, point_b):
    """Return the midpoint halfway between two points A and B."""
    x1, y1 = point_a
    x2, y2 = point_b

    # Average the x-coordinates and average the y-coordinates
    return ((x1 + x2) / 2, (y1 + y2) / 2)


# -----------------------------------------------------------------------------
def plot_circle(center, radius, start=0, stop=2 * pi):
    """Plot the outline of a circle or circular arc using Matplotlib."""
    center_x, center_y = center

    # Create 1,500 closely spaced angles so the plotted curve looks smooth
    angles = np.linspace(start, stop, 1500)

    # Convert polar coordinates (radius, angle) to Cartesian (x, y) arrays
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    # Plot the curve in solid black
    plt.plot(x_values, y_values, color="black")


# -----------------------------------------------------------------------------
def plot_label(point, text, offset=(0.015, 0.015)):
    """
    Place a text label near a given (x, y) point on the graph.

    Parameters:
        point: (x, y) coordinates of the point being labeled
        text: string label to display (e.g., "A", "M", "N(G)")
        offset: (dx, dy) nudge so the text doesn't overlap the dot or line
    """
    x, y = point
    dx, dy = offset
    plt.text(x + dx, y + dy, text, fontsize=11, fontweight="bold", fontstyle="italic")


# -----------------------------------------------------------------------------
def plot_line(point_a, point_b, style="-"):
    """
    Plot a straight line segment between two points.

    Parameters:
        point_a, point_b: endpoints written as (x, y) tuples
        style: Matplotlib line style ('-' for solid, '--' for dashed)
    """
    x1, y1 = point_a
    x2, y2 = point_b

    # plt.plot takes a list of x-values first, followed by a list of y-values
    plt.plot([x1, x2], [y1, y2], linestyle=style, color="black")


# -----------------------------------------------------------------------------
def plot_point(point):
    """Plot a single point as a circular dot on the graph."""
    x, y = point

    # 'ko' draws a black ('k') circle marker ('o')
    plt.plot(x, y, "ko", markersize=4)


# -----------------------------------------------------------------------------
def point_in_polygon(point, polygon):
    """
    Return True if a point lies inside a polygon using the ray-casting algorithm.
    Imagine shooting a laser horizontally to the right from the point and
    counting how many polygon edges it crosses (odd = inside, even = outside).
    """
    x, y = point
    num_vertices = len(polygon)
    inside = False

    # Start at the first vertex of the polygon
    x1, y1 = polygon[0]

    # Loop through every edge of the polygon
    for i in range(num_vertices + 1):
        # Modulo (%) wraps the index back to 0 when we reach the end of the list
        x2, y2 = polygon[i % num_vertices]

        # Check if the point's y-value lies vertically between the edge's endpoints
        if min(y1, y2) < y <= max(y1, y2):
            # Check if the point is to the left of the rightmost endpoint
            if x <= max(x1, x2) and y1 != y2:
                # Find where a horizontal line at height 'y' hits this edge
                x_intersection = (y - y1) * (x2 - x1) / (y2 - y1) + x1

                # If the edge is vertical or the intersection is to the right, flip 'inside'
                if x1 == x2 or x <= x_intersection:
                    inside = not inside

        # Advance to the next edge
        x1, y1 = x2, y2

    return inside


# -----------------------------------------------------------------------------
def quadratic_equation(coef_a, coef_b, coef_c):
    """
    Solve the quadratic equation: coef_a*x^2 + coef_b*x + coef_c = 0

    Returns:
        (x1, x2, True) where x1 <= x2.
        (0, 0, False) if there are no real solutions.
    """
    try:
        # Compute the discriminant (the expression inside the square root)
        discriminant = coef_b**2 - 4 * coef_a * coef_c

        # If discriminant is negative, sqrt() raises a ValueError (no real roots)
        square_root = sqrt(discriminant)

        # Calculate both roots using the quadratic formula
        x1 = (-coef_b - square_root) / (2 * coef_a)
        x2 = (-coef_b + square_root) / (2 * coef_a)

        # Ensure x1 is always the smaller (or equal) root
        if x1 > x2:
            x1, x2 = x2, x1

        return x1, x2, True

    # Catch negative discriminant (ValueError) or coef_a == 0 (ZeroDivisionError)
    except (ValueError, ZeroDivisionError):
        return 0, 0, False


# -----------------------------------------------------------------------------
def random_acute_triangle():
    """
    Return three (x, y) vertices of a random acute triangle.
    Base vertices are fixed at (0, 0) and (1, 0), and the third vertex is
    chosen above the semicircle of diameter 1 so all angles stay under 90 degrees.
    """
    x = uniform(0.0, 1.0)
    min_y = sqrt(x * (1.0 - x))
    y = uniform(min_y, 1.0)

    # Re-sample if floating-point rounding hits an exact boundary
    while not (0.0 < x < 1.0 and y * y > x * (1.0 - x)):
        x = uniform(0.0, 1.0)
        min_y = sqrt(x * (1.0 - x))
        y = uniform(min_y, 1.0)

    return (0.0, 0.0), (1.0, 0.0), (x, y)


# -----------------------------------------------------------------------------
# Main simulation loop: generate random acute triangles and verify collinearity
for _ in range(10**3):
    # Clear the previous drawing from the Matplotlib canvas
    plt.cla()

    # Generate triangle ABC with base BC along the x-axis from (0, 0) to (1, 0)
    B, C, A = random_acute_triangle()

    # Find the incenter I and inradius r of triangle ABC
    I, r = incircle(A, B, C)

    # M is the tangency point of the incircle on horizontal side BC
    M = (I[0], 0.0)

    # Find the equation y = m*x + b of side AC to locate tangency point N
    m = (A[1] - C[1]) / (A[0] - C[0])
    b = A[1] - m * A[0]
    N, _, ok = line_circle_intersection(I, r, (m, b))
    if not ok:
        continue

    # E and F are the midpoints of sides AB and AC, respectively
    E = mid_point(A, B)
    F = mid_point(A, C)

    # D is the intersection of midline EF and angle bisector BI
    D, found_d = line_intersection_from_points(I, B, E, F)

    # Match the problem diagram where D lies outside triangle ABC (to the right of AC)
    if not found_d or point_in_polygon(D, [A, B, C]):
        continue

    # Plot the key points M, N, and D
    plot_point(M)
    plot_point(N)
    plot_point(D)

    # Draw solid lines matching the problem figure
    plot_line(A, B, style="-")
    plot_line(B, C, style="-")
    plot_line(A, C, style="-")
    plot_line(E, D, style="-")
    plot_line(B, D, style="-")

    # Draw dashed construction lines matching the problem figure
    plot_line(M, D, style="--")
    plot_line(A, D, style="--")
    plot_line(A, I, style="--")
    plot_line(M, I, style="--")
    plot_line(C, I, style="--")
    plot_line(N, I, style="--")

    # Draw the inscribed circle centered at I
    plot_circle(I, r)

    # Add coordinate labels matching the reference diagram
    plot_label(A, "A", offset=(-0.015, 0.02))
    plot_label(B, "B", offset=(-0.045, -0.01))
    plot_label(C, "C", offset=(0.02, -0.01))
    plot_label(D, "D", offset=(0.02, -0.01))
    plot_label(E, "E", offset=(-0.045, 0.0))
    plot_label(F, "F", offset=(0.015, 0.02))
    plot_label(I, "I", offset=(-0.04, 0.0))
    plot_label(M, "M", offset=(-0.015, -0.055))
    plot_label(N, "N(G)", offset=(0.025, -0.01))

    # Numerically verify collinearity: if M, N, and D lie on a straight line,
    # then the distance MN + DN must equal the total distance DM
    MN = distance(M, N)
    DN = distance(D, N)
    DM = distance(D, M)

    # Display the numerical check in the plot title
    plt.title(f"MN + DN = {MN + DN:0.3f}, DM = {DM:0.3f}")
    plt.axis("equal")
    plt.axis("off")
    plt.pause(2)

plt.show()
