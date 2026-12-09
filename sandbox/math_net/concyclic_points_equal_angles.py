"""
Jim McCleery
December 8, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=chn_2022_5809fa
"""

# -----------------------------------------------------------------------------
# Import standard math functions and constants needed for geometry
from math import pi, sqrt, sin, cos, tan, acos, atan
# Import random's uniform function to generate random decimal numbers in a range
from random import uniform
# Import NumPy (aliased as 'np') for fast array math and trigonometry
import numpy as np
# Import Matplotlib's pyplot module (aliased as 'plt') for drawing shapes
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Return the straight-line distance between two points.

    Parameters:
        A, B: points written as (x, y) tuples

    Example:
        distance((0, 0), (3, 4)) returns 5.0
    """
    # Unpack both point tuples into separate x and y variables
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

    return (x1, y1), (x2, y2), True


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
def point_in_polygon(P, polygon):
    """
    Return True if a point lies inside a polygon using the ray-casting algorithm.
    Imagine shooting a laser beam horizontally to the right from point P and
    counting how many polygon edges it crosses (odd = inside, even = outside).

    Parameters:
        P: point written as (x, y)
        polygon: list of points such as [(0, 0), (5, 0), (5, 4), (0, 4)]
    """
    # Unpack the test point's coordinates
    x, y = P

    number_of_vertices = len(polygon)
    # Start assuming the point is outside; flip this boolean each time a ray crosses an edge
    inside = False

    # Start at the first vertex of the polygon
    x1, y1 = polygon[0]

    # Loop through every edge of the polygon
    for i in range(number_of_vertices + 1):
        # Use modulo (%) to wrap the index back to 0 when reaching the end of the list
        x2, y2 = polygon[i % number_of_vertices]

        # Check if the point's y-value lies vertically between the edge's endpoints
        if min(y1, y2) < y <= max(y1, y2):
            # Check if the point is to the left of the rightmost endpoint of the edge
            if x <= max(x1, x2):
                # Avoid horizontal edges (where y1 == y2)
                if y1 != y2:
                    # Find the x-coordinate where a horizontal line at height 'y' hits this edge
                    x_intersection = (y - y1) * (x2 - x1) / (y2 - y1) + x1

                    # If the edge is vertical or the intersection is to the right of P, flip 'inside'
                    if x1 == x2 or x <= x_intersection:
                        inside = not inside

        # Advance to the next edge by making the current end vertex the next start vertex
        x1, y1 = x2, y2

    return inside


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

        # If discriminant is negative, sqrt() raises a ValueError (no real roots)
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
def label_point(point, label, offset=(0, 0)):
    """
    Place a text label near a given (x, y) point on the plot.

    Parameters:
        point: (x, y) tuple of the coordinate to label
        label: string text to display (e.g., 'A')
        offset: (dx, dy) tuple to nudge the text slightly away from lines/dots
    """
    x = point[0] + offset[0]
    y = point[1] + offset[1]
    plt.text(x, y, label, fontsize=12, fontweight="bold", fontstyle="italic",
             ha="center", va="center")


# =============================================================================
# MAIN SCRIPT: Generate 100 random valid configurations and plot each one
# =============================================================================
for _ in range(100):
    plt.cla()
    # Keep generating random points until we find one that satisfies all geometry rules
    while True:
        # Define a unit circle centered at the origin (0, 0) with radius 1
        circle_center, circle_radius = (0, 0), 1

        # Pick three random angles on the upper half of the unit circle for C, L, and K
        angle_C = uniform(0, pi / 4)
        C = (cos(angle_C), sin(angle_C))

        angle_L = uniform(pi / 4, pi / 2)
        L = (cos(angle_L), sin(angle_L))

        angle_K = uniform(pi / 2, 3 * pi / 4)
        K = (cos(angle_K), sin(angle_K))

        # Place B symmetrically across the y-axis from C so B, K, L, C all lie on the circle
        B = (-C[0], C[1])

        # Pick a random point A above the circle
        A = (uniform(K[0], L[0]), uniform(circle_radius, 2))

        # Check that both K and L lie strictly inside triangle ABC; if not, try again
        if not point_in_polygon(K, [A, B, C]):
            continue
        if not point_in_polygon(L, [A, B, C]):
            continue

        # Find the slope (m) and y-intercept (b) of line AK, then intersect it with the circle
        m_AK = (A[1] - K[1]) / (A[0] - K[0])
        b_AK = A[1] - m_AK * A[0]
        X, _, _ = line_circle_intersection(circle_center, circle_radius, (m_AK, b_AK))

        # Find the slope (m) and y-intercept (b) of line AL, then intersect it with the circle
        m_AL = (A[1] - L[1]) / (A[0] - L[0])
        b_AL = A[1] - m_AL * A[0]
        _, Y, _ = line_circle_intersection(circle_center, circle_radius, (m_AL, b_AL))

        # Measure angle BCK using the Law of Cosines
        angle_BCK, _ = law_of_cosines(distance(B, C), distance(C, K), distance(B, K))

        # Construct line KD by rotating the direction of line AK by angle BCK (so angle AKD = angle BCK)
        m_KD = tan(atan((A[1] - K[1]) / (A[0] - K[0])) + angle_BCK)
        b_KD = K[1] - m_KD * K[0]

        # Find the equation of side AB and intersect it with line KD to locate point D
        m_AB = (A[1] - B[1]) / (A[0] - B[0])
        b_AB = A[1] - m_AB * A[0]
        D, _ = intersection_of_lines((m_KD, b_KD), (m_AB, b_AB))

        # Calculate angles ALD and BCL using the Law of Cosines
        angle_ALD, _ = law_of_cosines(distance(A, L), distance(L, D), distance(A, D))
        angle_BCL, _ = law_of_cosines(distance(B, C), distance(C, L), distance(B, L))

        # Stop searching once angle ALD matches angle BCL within a tiny tolerance
        if abs(angle_ALD - angle_BCL) < 0.0001:
            break

    # Draw the circle and all geometric line segments
    plot_circle(circle_center, circle_radius)
    plot_line(A, B)
    plot_line(A, C)
    plot_line(C, B)

    plot_line(K, C)
    plot_line(L, C)

    plot_line(A, X)
    plot_line(A, Y)

    plot_line(B, X)
    plot_line(B, Y)

    plot_line(K, D)
    plot_line(D, L)

    # Add coordinate labels matching the reference diagram (nudged slightly for readability)
    label_point(A, "A", offset=(0.0, 0.08))
    label_point(B, "B", offset=(-0.09, 0.0))
    label_point(C, "C", offset=(0.09, 0.0))
    label_point(D, "D", offset=(-0.09, 0.02))
    label_point(K, "K", offset=(-0.02, -0.10))
    label_point(L, "L", offset=(0.0, -0.10))

    # Measure AK and AL to verify numerically that AK = AL
    AL = distance(A, L)
    AK = distance(A, K)

    # Format and display the final plot
    plt.title(f"The length of AK is {AK:0.3f}, the length of AL is {AL:0.3f}.")
    plt.axis("equal")
    plt.axis("off")
    plt.pause(1)
plt.show()
