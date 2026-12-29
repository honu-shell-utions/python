# Jim McCleery
# December 29, 2026
# Kailua-Kona, HI
#
# https://mathnet.mit.edu/explorer.html?p=chn_2011_98ea90

# Import standard math functions and constants we need for geometry
from math import pi, sqrt, acos
# Import uniform to pick random decimal numbers within a range
from random import uniform
# Import NumPy (aliased as 'np') for creating arrays of numbers for plotting
import numpy as np
# Import Matplotlib's pyplot module (aliased as 'plt') for drawing shapes
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Return the straight-line distance between two points.

    Parameters:
        A, B: points written as (x, y) tuples
    """
    # Unpack each (x, y) tuple into separate variables
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def incircle(A, B, C):
    """
    Find the incircle of a triangle (the largest circle that fits inside it,
    touching all three sides).

    Parameters:
        A, B, C: triangle vertices written as (x, y) tuples

    Returns:
        (center, radius) where center is an (x, y) tuple.
    """
    # Unpack the coordinates of the three vertices
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    # Calculate the length of each side (side 'a' is opposite vertex A, etc.)
    a = distance(B, C)
    b = distance(A, C)
    c = distance(A, B)

    # Calculate the semiperimeter (half of the triangle's perimeter)
    s = (a + b + c) / 2

    # Use Heron's formula to calculate the triangle's area
    area = sqrt(s * (s - a) * (s - b) * (s - c))

    # The inradius equals the area divided by the semiperimeter
    radius = area / s

    # Compute the incenter as a weighted average of the three vertices
    center_x = (a * x1 + b * x2 + c * x3) / (a + b + c)
    center_y = (a * y1 + b * y2 + c * y3) / (a + b + c)

    return (center_x, center_y), radius


# -----------------------------------------------------------------------------
def law_of_cosines(d1, d2, side):
    """
    Find an angle of a triangle using the Law of Cosines.
    The angle returned is opposite 'side'.

    Returns:
        (angle, True) if successful (angle is in radians)
        (0, False) otherwise
    """
    try:
        # Rearrange c^2 = a^2 + b^2 - 2ab*cos(C) to solve for cos(angle)
        cosine_value = (d1**2 + d2**2 - side**2) / (2 * d1 * d2)

        # Keep the value strictly between -1 and 1 to prevent rounding errors in acos()
        cosine_value = max(-1, min(1, cosine_value))

        # Inverse cosine converts the ratio back into an angle in radians
        angle = acos(cosine_value)

        return angle, True

    # Catch invalid inputs (for example, division by zero)
    except (ValueError, ZeroDivisionError):
        return 0, False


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

    # Create 1,500 evenly spaced angles so the circle looks smooth
    angles = np.linspace(start, stop, 1500)

    # Convert polar coordinates (radius, angle) into x and y coordinates
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    plt.plot(x_values, y_values)


# -----------------------------------------------------------------------------
def plot_line(A, B):
    """
    Plot a straight line segment between two points.

    Parameters:
        A, B: endpoints written as (x, y) tuples
    """
    x1, y1 = A
    x2, y2 = B

    # plt.plot expects a list of x-values first, then a list of y-values
    plt.plot([x1, x2], [y1, y2])


# -----------------------------------------------------------------------------
def plot_point(A):
    """
    Plot a single point as a circular dot on the graph.

    Parameters:
        A: point written as (x, y)
    """
    x, y = A

    # The 'o' format string draws a dot marker at (x, y)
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
        # Compute the discriminant (the value inside the square root)
        discriminant = B**2 - 4 * A * C
        square_root = sqrt(discriminant)

        # Calculate both roots using the quadratic formula
        x1 = (-B - square_root) / (2 * A)
        x2 = (-B + square_root) / (2 * A)

        # Swap values if needed so x1 is always the smaller root
        if x1 > x2:
            x1, x2 = x2, x1

        return x1, x2, True

    # Catch negative discriminant (no real roots) or A == 0 (division by zero)
    except (ValueError, ZeroDivisionError):
        return 0, 0, False


# -----------------------------------------------------------------------------
def triangle_area_heron(a, b, c):
    """
    Find the area of a triangle given its three side lengths using Heron's formula.

    Returns:
        (area, True) if the side lengths form a valid triangle
        (0, False) otherwise
    """
    try:
        # Calculate the semiperimeter (half of the perimeter)
        s = (a + b + c) / 2

        # Apply Heron's formula: sqrt(s * (s - a) * (s - b) * (s - c))
        area = sqrt(s * (s - a) * (s - b) * (s - c))

        return area, True

    # Raised if the value inside sqrt() is negative
    except ValueError:
        return 0, False


# -----------------------------------------------------------------------------
def ellipse_y(x):
    """
    Return the positive y-value on the ellipse x^2/36 + y^2/4 = 1 for a given x.
    """
    return sqrt(36 - x**2) / 3


# -----------------------------------------------------------------------------
# Main program

# Generate x-values across the ellipse (-6 to 6) and compute the top and bottom halves
x = np.linspace(-6, 6, 1000)
y_top = [ellipse_y(val) for val in x]
y_bottom = [-ellipse_y(val) for val in x]

# Fixed point P from the problem statement
P = (3 * sqrt(2), sqrt(2))

# Search for a line y = (1/3)x + b below P (so b < 0) where angle APB is 60 degrees (pi/3)
# Substituting y = (1/3)x + b into x^2 + 9y^2 = 36 gives: 2x^2 + 6bx + (9b^2 - 36) = 0
# For real intersections, b must be between -2*sqrt(2) and 2*sqrt(2).
while True:
    # Pick a random y-intercept b below the origin (so P stays to the top-left of line l)
    b = uniform(-2 * sqrt(2), 0)

    # Solve for the x-coordinates where line l intersects the ellipse
    xa, xb, ok = quadratic_equation(2, 6 * b, 9 * b**2 - 36)
    if not ok:
        continue

    # Calculate the matching y-coordinates using the line equation y = (1/3)x + b
    ya = xa / 3 + b
    yb = xb / 3 + b
    A = (xa, ya)
    B = (xb, yb)

    # Calculate the three side lengths of triangle PAB
    d1 = distance(A, P)
    d2 = distance(B, P)
    d3 = distance(A, B)

    # Find angle APB using the Law of Cosines
    APB, _ = law_of_cosines(d1, d2, d3)

    # Stop searching once angle APB is very close to 60 degrees (pi/3 radians)
    if abs(APB - pi / 3) < 0.00001:
        break

# Find the inscribed circle (incircle) of triangle PAB
IC, ICr = incircle(A, B, P)

# Plot the ellipse and the x- and y-axes
plt.plot(x, y_top, color="black")
plt.plot(x, y_bottom, color="black")
plot_line((-7, 0), (7, 0))
plot_line((0, 3), (0, -3))

# Plot triangle PAB and its incircle
plot_circle(IC, ICr)
plot_point(IC)
plot_point(A)
plot_point(B)
plot_point(P)
plot_line(A, B)
plot_line(P, B)
plot_line(A, P)

# Add coordinate labels matching Fig. 11.1 (with small offsets so text doesn't touch lines)
plt.text(-0.5, -0.5, "O", fontsize=12)
plt.text(7.1, -0.2, "x", fontsize=12, style="italic")
plt.text(-0.5, 2.8, "y", fontsize=12, style="italic")
plt.text(P[0] + 0.15, P[1] + 0.25, "P", fontsize=12, style="italic")
plt.text(A[0] - 0.35, A[1] - 0.65, "A", fontsize=12, style="italic")
plt.text(B[0] + 0.2, B[1] - 0.45, "B", fontsize=12, style="italic")

# Calculate the area of triangle PAB and display it in the title
area, _ = triangle_area_heron(d1, d2, d3)
plt.title(f"The area of triangle PAB is {area:.4f}.")
plt.axis("equal")
plt.axis("off")
plt.show()
