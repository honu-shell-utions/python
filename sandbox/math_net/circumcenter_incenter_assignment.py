"""
Jim McCleery
January 1, 2027
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=chn_2009_98a400

This script demonstrates the geometry theorem pictured in the problem:
Given a triangle ABC with circumcenter O and incenter I, we can find a second
triangle DEF inscribed in the same circumcircle that shares both O and I.
"""

# Import standard math functions and constants needed for geometry
from math import pi, sqrt, sin, cos
# Import NumPy (aliased as 'np') for creating smooth angle arrays for circles
import numpy as np
# Import Matplotlib's pyplot module (aliased as 'plt') for drawing shapes
import matplotlib.pyplot as plt
# Import uniform to generate random floating-point numbers within a range
from random import uniform


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Return the straight-line distance between two points.

    Parameters:
        A, B: points written as (x, y) tuples
    """
    # Unpack both (x, y) tuples into individual variables
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def circumcircle(A, B, C):
    """
    Find the unique circle passing through three points.

    Parameters:
        A, B, C: three points written as (x, y) tuples

    Returns:
        (center, radius, True) if the circle is found.
        ((0, 0), 0, False) if the three points lie on a straight line.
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

        # Calculate the center coordinates (if points are collinear, M11 is 0)
        center_x = 0.5 * M12 / M11
        center_y = -0.5 * M13 / M11
        center = (center_x, center_y)

        # Since all three points lie on the circle, distance to A is the radius
        radius = distance(A, center)

        return center, radius, True

    # Catch division by zero (points in a straight line) or invalid math operations
    except (ValueError, ZeroDivisionError):
        return (0, 0), 0, False


# -----------------------------------------------------------------------------
def incircle(A, B, C):
    """
    Find the incircle of a triangle (the largest circle that fits inside it,
    tangent to all three sides).

    Parameters:
        A, B, C: triangle vertices written as (x, y) tuples

    Returns:
        (center, radius) where center is the incenter (I) of the triangle.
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
def random_acute_triangle():
    """Return three (x, y) vertices of a random acute triangle."""
    # Place the first two vertices on the x-axis at (0, 0) and (1, 0)
    # Pick x between 0 and 1, then pick y above the semicircle to keep it acute
    x = uniform(0.0, 1.0)
    min_y = sqrt(x * (1.0 - x))
    y = uniform(min_y, 1.0)

    # Loop again if floating-point rounding accidentally hits the boundary
    while not (0.0 < x < 1.0 and y * y > x * (1.0 - x)):
        x = uniform(0.0, 1.0)
        min_y = sqrt(x * (1.0 - x))
        y = uniform(min_y, 1.0)

    return (0.0, 0.0), (1.0, 0.0), (x, y)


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

    # Create 1,500 closely spaced angles so the curve looks completely smooth
    angles = np.linspace(start, stop, 1500)

    # Convert polar coordinates (radius, angle) to Cartesian (x, y) arrays
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    # Plot the circle outline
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

    # plt.plot expects a list of x-values first, then a list of y-values
    plt.plot([x1, x2], [y1, y2])


# -----------------------------------------------------------------------------
def plot_point(A, label=""):
    """
    Plot a single point as a dot on the graph, with an optional text label.

    Parameters:
        A: point written as (x, y)
        label: text label to draw near the point (e.g., "A", "O", "I")
    """
    # Unpack the x and y coordinates
    x, y = A

    # The 'o' format string tells Matplotlib to draw a circle marker
    plt.plot(x, y, "o")

    # If a label was provided, place it slightly offset from the point
    if label:
        plt.annotate(
            label,
            (x, y),
            textcoords="offset points",
            xytext=(6, 6),
            fontsize=11,
            fontweight="bold",
        )


# -----------------------------------------------------------------------------
# Main animation loop: draw 100 random examples
for k in range(1,101):
    # Clear the previous frame before drawing the next one
    plt.cla()

    # Generate a random acute triangle ABC
    B, C, A = random_acute_triangle()

    # Find the circumcircle (center O) and incircle (center I) of triangle ABC
    O, O_radius, _ = circumcircle(A, B, C)
    I, I_radius = incircle(A, B, C)

    # Search for a second triangle DEF on the same circumcircle
    # whose circumcenter and incenter match O and I very closely
    while True:
        # Pick random angles for D, E, and F along the circumcircle
        theta_D = uniform(pi / 2, pi)
        D = (O[0] + O_radius * cos(theta_D), O[1] + O_radius * sin(theta_D))

        theta_E = uniform(pi, 2 * pi)
        E = (O[0] + O_radius * cos(theta_E), O[1] + O_radius * sin(theta_E))

        theta_F = uniform(0, pi / 2)
        F = (O[0] + O_radius * cos(theta_F), O[1] + O_radius * sin(theta_F))

        # Calculate the centers for triangle DEF
        O_prime, _, _ = circumcircle(D, E, F)
        I_prime, _ = incircle(D, E, F)

        # Measure how far apart the new centers are from the original O and I
        d1 = distance(O, O_prime)
        d2 = distance(I, I_prime)

        # Stop searching once the centers match within a tiny tolerance
        if d1 + d2 < 0.001:
            break

    # Draw triangle ABC
    plot_line(A, B)
    plot_line(B, C)
    plot_line(A, C)

    # Draw triangle DEF
    plot_line(D, E)
    plot_line(E, F)
    plot_line(F, D)

    # Draw the circumcircle and incircle
    plot_circle(O, O_radius)
    plot_circle(I, I_radius)

    # Draw and label the key points from the problem image (A, B, C, D, E, F, O, I)
    plot_point(A, "A")
    plot_point(B, "B")
    plot_point(C, "C")
    plot_point(D, "D")
    plot_point(E, "E")
    plot_point(F, "F")
    plot_point(O, "O")
    plot_point(I, "I")

    plt.title(f'Trial {k} out of 100.')
    # Keep the x and y scales equal so circles look round instead of oval
    plt.axis("equal")
    # Hide the axes and tick marks for a cleaner geometric diagram
    plt.axis("off")
    # Pause for 2 seconds so you can view each triangle pair before the next one draws
    plt.pause(2)

# Keep the final plot window open when the loop finishes
plt.show()
