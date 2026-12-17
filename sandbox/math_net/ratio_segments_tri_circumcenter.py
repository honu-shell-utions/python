# -----------------------------------------------------------------------------
# Jim McCleery
# December 17, 2026
# Kailua-Kona, HI
#
# https://mathnet.mit.edu/explorer.html?p=chn_2002_c95eac
# -----------------------------------------------------------------------------

# Import standard math constants and functions for geometry calculations
from math import pi, sqrt, sin, cos
# Import uniform to pick random decimal numbers within a given range
from random import uniform
# Import NumPy (nicknamed 'np') to generate smooth arrays of angles for drawing circles
import numpy as np
# Import Matplotlib's pyplot (nicknamed 'plt') to create and display our graph
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Calculate the straight-line distance between two points.

    Parameters:
        A, B: points written as (x, y) tuples
    """
    # Unpack each (x, y) tuple into separate variables
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: sqrt((x2 - x1)^2 + (y2 - y1)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def circumcircle(A, B, C):
    """
    Find the unique circle that passes through all three vertices of a triangle.

    Parameters:
        A, B, C: three points written as (x, y) tuples

    Returns:
        (center, radius, True) if a valid circle exists.
        ((0, 0), 0, False) if the three points lie on a single straight line.
    """
    # Unpack the coordinates of the three points
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    try:
        # Pre-calculate x^2 + y^2 for each point to keep the math readable
        s1 = x1**2 + y1**2
        s2 = x2**2 + y2**2
        s3 = x3**2 + y3**2

        # Use determinants to solve for the circle's center
        M11 = x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3
        M12 = s1 * y2 + s2 * y3 + s3 * y1 - s2 * y1 - s3 * y2 - s1 * y3
        M13 = s1 * x2 + s2 * x3 + s3 * x1 - s2 * x1 - s3 * x2 - s1 * x3

        center_x = 0.5 * M12 / M11
        center_y = -0.5 * M13 / M11
        center = (center_x, center_y)

        # The radius is the distance from the center to any vertex (here, A)
        radius = distance(A, center)
        return center, radius, True

    # Handle errors if the points are collinear (M11 is 0)
    except (ValueError, ZeroDivisionError):
        return (0, 0), 0, False


# -----------------------------------------------------------------------------
def line_intersection_from_points(A, B, C, D):
    """
    Find where two lines intersect.
    Line 1 passes through A and B; Line 2 passes through C and D.

    Returns:
        (P, True) where P is the intersection (x, y) tuple.
        ((0, 0), False) if the lines are parallel or vertical.
    """
    # Unpack all four points
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C
    x4, y4 = D

    try:
        # Calculate the slope (rise / run) of each line
        slope1 = (y2 - y1) / (x2 - x1)
        slope2 = (y4 - y3) / (x4 - x3)

        # Find the x-coordinate where the two line equations are equal
        x = (y1 - slope1 * x1 - y3 + slope2 * x3) / (slope2 - slope1)
        # Plug x back into the first line's equation to get y
        y = y1 + slope1 * (x - x1)

        return (x, y), True

    # Catch division by zero (vertical or parallel lines)
    except ZeroDivisionError:
        return (0, 0), False


# -----------------------------------------------------------------------------
def plot_circle(C, radius, start=0, stop=2 * pi):
    """Draw the outline of a circle centered at C with the given radius."""
    center_x, center_y = C

    # Create 1,500 evenly spaced angles from 0 to 2*pi for a smooth curve
    angles = np.linspace(start, stop, 1500)

    # Convert polar coordinates (radius, angle) to Cartesian (x, y) coordinates
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    plt.plot(x_values, y_values)


# -----------------------------------------------------------------------------
def plot_line(A, B):
    """Draw a straight line segment connecting point A and point B."""
    x1, y1 = A
    x2, y2 = B
    plt.plot([x1, x2], [y1, y2])


# -----------------------------------------------------------------------------
def plot_point(A):
    """Draw a single point as a circular dot ('o') on the graph."""
    x, y = A
    plt.plot(x, y, "o")


# -----------------------------------------------------------------------------
def label_point(P, text, dx=0.0, dy=0.0):
    """
    Place a text label near a point on the graph.

    Parameters:
        P: (x, y) coordinates of the point
        text: the label string (e.g., 'A')
        dx, dy: small horizontal/vertical offsets so the text doesn't sit on the dot
    """
    x, y = P
    plt.text(x + dx, y + dy, text, fontsize=11, fontweight="bold", ha="center", va="center")


# -----------------------------------------------------------------------------
# Main Simulation Loop
# -----------------------------------------------------------------------------
AB = 1
alpha = pi / 3  # Angle A = 60 degrees (in radians)

# Run 100 random triangles to verify that (MH + NH) / OH stays constant
for _ in range(100):
    # Clear the previous drawing before plotting the next random triangle
    plt.cla()

    # Pick a random angle B between 30 and 60 degrees so AB > AC holds
    beta = uniform(pi / 6, pi / 3)
    # Angles in a triangle always add up to 180 degrees (pi radians)
    gamma = pi - alpha - beta

    # Use the Law of Sines to find the length of side BC
    BC = AB * sin(alpha) / sin(gamma)

    # Place B at the origin (0, 0), C along the x-axis, and compute A using trig
    B = (0, 0)
    C = (BC, 0)
    A = (AB * cos(beta), AB * sin(beta))

    # Find the circumcenter O and circumradius r of triangle ABC
    O, r, _ = circumcircle(A, B, C)

    # Find point E where the altitude from B meets side AC at a 90-degree angle
    B_prime = (cos(pi / 2 - gamma), sin(pi / 2 - gamma))
    E, _ = line_intersection_from_points(B, B_prime, C, A)

    # Find point F where the altitude from C meets side AB at a 90-degree angle
    C_prime = (C[0] + cos(pi / 2 + beta), sin(pi / 2 + beta))
    F, _ = line_intersection_from_points(C, C_prime, B, A)

    # Find orthocenter H where altitudes BE and CF intersect
    H, _ = line_intersection_from_points(B, E, C, F)

    # Measure key distances to place points M and N on segments BH and HF
    CF = distance(C, F)
    CH = distance(C, H)
    BH = distance(B, H)

    # Choose equal distances BM = CN so M lies on BH and N lies on HF
    BM = CN = uniform(CH, min(CF, BH))
    M = (BM * cos(pi / 2 - gamma), BM * sin(pi / 2 - gamma))
    N = (BC + CN * cos(pi / 2 + beta), CN * sin(pi / 2 + beta))

    # Draw the triangle sides, altitudes, circumcircle, and key points
    plot_line(B, C)
    plot_line(A, B)
    plot_line(A, C)
    plot_line(B, E)
    plot_line(F, C)
    plot_circle(O, r)

    plot_point(M)
    plot_point(N)
    plot_point(O)

    # Add coordinate labels matching the diagram (with small offsets for readability)
    label_point(A, "A", dy=0.06)
    label_point(B, "B", dx=-0.05, dy=-0.04)
    label_point(C, "C", dx=0.05, dy=-0.04)
    label_point(E, "E", dx=0.05, dy=0.02)
    label_point(F, "F", dx=-0.05, dy=0.03)
    label_point(H, "H", dx=0.03, dy=0.05)
    label_point(M, "M", dx=-0.01, dy=-0.06)
    label_point(N, "N", dx=0.04, dy=0.04)
    label_point(O, "O", dx=-0.04, dy=0.05)

    # Calculate the ratio (MH + NH) / OH and display it in the title
    d1 = distance(M, H)
    d2 = distance(N, H)
    d3 = distance(O, H)
    plt.title(f"(MH + NH) / OH = {(d1 + d2) / d3:.6f}")

    # Keep x and y scales equal so circles look round, and hide the axes
    plt.axis("equal")
    plt.axis("off")

    # Pause 1 second so you can inspect each figure before it updates
    plt.pause(1)

# Keep the final plot window open when the loop finishes
plt.show()
