"""
Jim McCleery
December 11, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=chn_2003_187d58
"""

# Import specific math functions and constants we need for geometry
from math import pi, sqrt, sin, cos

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
        # Pre-calculate x^2 + y^2 for each point to simplify the formulas below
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

    Example:
        distance((0, 0), (3, 4)) returns 5.0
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
def line_intersection_from_points(A, B, C, D):
    """
    Find the intersection of two lines defined by pairs of points.
    Line 1 passes through A and B; Line 2 passes through C and D.

    Parameters:
        A, B, C, D: points written as (x, y) tuples

    Returns:
        (P, True) if the lines intersect, where P is an (x, y) tuple.
        ((0, 0), False) if the intersection cannot be found.

    Note:
        This slope-based version does not handle vertical lines.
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
def plot_point(A, label="", offset=(0.04, 0.04)):
    """
    Plot a single point as a circular dot and optionally place a text label near it.

    Parameters:
        A: point written as (x, y)
        label: text string to display next to the point (e.g., "A")
        offset: (dx, dy) tuple nudging the text away from the dot so they don't overlap
    """
    # Unpack the x and y coordinates
    x, y = A

    # The 'o' format string tells Matplotlib to draw a circle marker instead of a line
    plt.plot(x, y, "o")

    # If a label was provided, draw it slightly offset from the dot
    if label:
        dx, dy = offset
        plt.text(x + dx, y + dy, label, fontsize=12, fontweight="bold")


# -----------------------------------------------------------------------------
# Main Geometry Construction & Plotting
# -----------------------------------------------------------------------------

# Choose an angle to define the parallel lines DG and BF
theta = 1.2* pi / 3

# Define the main circle centered at the origin (0, 0) with radius 1
CC = (0, 0)
CCr = 1

# Define points A, B, C, and D inscribed on the unit circle (with diameter AC)
A = (0, 1)
B = (-sqrt(3) / 2, 1 / 2)
C = (0, -1)
D = (sqrt(3) / 2, 1 / 2)

# E is the intersection of diameter AC and chord BD
E = (0, 1 / 2)

# Create temporary helper points (B_prime and D_prime) at angle theta from B and D
# so we can construct two parallel lines passing through B and D
B_prime = (B[0] + cos(theta), B[1] + sin(theta))
D_prime = (D[0] + cos(theta), D[1] + sin(theta))

# Extend DA through A to meet the line from B at point F
# Note: The underscore '_' ignores the True/False success flag returned by the function
F, _ = line_intersection_from_points(B, B_prime, A, D)

# Extend BA through A to meet the parallel line from D at point G
G, _ = line_intersection_from_points(D, D_prime, A, B)

# Find the slope (m1) and y-intercept (b1) of line FG
m1 = (F[1] - G[1]) / (F[0] - G[0])
b1 = F[1] - m1 * F[0]

# A line perpendicular to FG has a negative reciprocal slope: m2 = -1 / m1
# Find the y-intercept (b2) so this perpendicular line passes through point C
m2 = -1 / m1
b2 = C[1] - m2 * C[0]

# Extend GF to point H where the perpendicular line from C meets it
H, _ = intersection_of_lines((m1, b1), (m2, b2))

# Find the circle passing through B, E, and F (which should also pass through H)
CC2, CC2r, _ = circumcircle(B, E, F)

# Draw the main circle and all geometric line segments from the problem diagram
plot_circle(CC, CCr)
plot_line(A, C)
plot_line(B, G)
plot_line(D, G)
plot_line(D, F)
plot_line(B, F)
plot_line(B, D)
plot_line(G, H)
plot_line(H, C)

# Plot all eight points and position their labels to match the reference figure
plot_point(A, "A", offset=(-0.03, 0.06))
plot_point(B, "B", offset=(-0.14, -0.02))
plot_point(C, "C", offset=(-0.03, -0.14))
plot_point(D, "D", offset=(0.06, -0.02))
plot_point(E, "E", offset=(0.04, -0.11))
plot_point(F, "F", offset=(0.06, 0.08))
plot_point(G, "G", offset=(0.05, 0.03))
plot_point(H, "H", offset=(-0.15, 0.0))

# Draw the second circle to visually verify that B, E, F, and H lie on one circle
plot_circle(CC2, CC2r)

# Configure the chart title, keep x/y scales equal so circles aren't stretched, and display
plt.title("Points B, E, F, and H lie on the smaller circle.")
plt.axis("equal")
plt.axis("off")
plt.show()
