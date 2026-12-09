"""
Jim McCleery
December 9, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=chn_2013_068f9c
"""

# Import standard math functions and constants needed for geometry
from math import pi, sqrt, sin, cos
# Import uniform to generate random floating-point numbers within a range
from random import uniform
# Import NumPy (aliased as 'np') for array math and trigonometry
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
    # Unpack both point tuples into x and y variables
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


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
def label_point(P, text, dx=0.0, dy=0.0, ha="center", va="center"):
    """
    Place a text label near a point on the plot.

    Parameters:
        P: (x, y) coordinate tuple of the point
        text: string label to display
        dx, dy: horizontal and vertical offsets so the label doesn't overlap lines
        ha, va: horizontal and vertical text alignment
    """
    x, y = P
    plt.text(
        x + dx,
        y + dy,
        text,
        fontsize=12,
        fontstyle="italic",
        ha=ha,
        va=va,
    )


# -----------------------------------------------------------------------------
# Main simulation loop: generate and plot 25 random valid configurations
for _ in range(25):
    # Clear the previous drawing from the Matplotlib axes
    plt.cla()

    # Define the circle center at the origin (0, 0) with a random radius
    CC = (0, 0)
    CCr = uniform(1, 10)

    # Search for four points A, B, C, D on the circle such that extending CE and DF
    # meets the circle at the same upper-arc point P
    while True:
        # Place A in Quadrant II, B in Quadrant I, C in Quadrant III, D in Quadrant IV
        theta_A = uniform(pi / 2, pi)
        A = (CCr * cos(theta_A), CCr * sin(theta_A))

        theta_B = uniform(0, pi / 2)
        B = (CCr * cos(theta_B), CCr * sin(theta_B))

        theta_C = uniform(pi, 3 * pi / 2)
        C = (CCr * cos(theta_C), CCr * sin(theta_C))

        theta_D = uniform(3 * pi / 2, 2 * pi)
        D = (CCr * cos(theta_D), CCr * sin(theta_D))

        # Divide chord AB into three equal segments: AE = EF = FB
        r = distance(A, B) / 3
        m = (A[1] - B[1]) / (A[0] - B[0])
        b = A[1] - m * A[0]
        chord_AB = (m, b)

        # Find E (distance r from A toward B) and F (distance r from B toward A)
        _, E, _ = line_circle_intersection(A, r, chord_AB)
        F, _, _ = line_circle_intersection(B, r, chord_AB)

        # Extend line CE to intersect the circle on the upper half (y > 0) at P1
        m = (C[1] - E[1]) / (C[0] - E[0])
        b = C[1] - m * C[0]
        Pa, Pb, _ = line_circle_intersection(CC, CCr, (m, b))
        P1 = Pa if Pa[1] > 0 else Pb

        # Extend line DF to intersect the circle on the upper half (y > 0) at P2
        m = (D[1] - F[1]) / (D[0] - F[0])
        b = D[1] - m * D[0]
        Pa, Pb, _ = line_circle_intersection(CC, CCr, (m, b))
        P2 = Pa if Pa[1] > 0 else Pb

        # Stop searching once P1 and P2 converge to the same point P
        if distance(P1, P2) < 0.0001:
            P = P1
            break

    # Verify the theorem's identity numerically: EF * CD = AC * BD
    d1 = distance(E, F) * distance(C, D)
    d2 = distance(A, C) * distance(B, D)

    # Draw the points, circle, chords, and secant lines
    plot_point(E)
    plot_point(F)
    plot_circle(CC, CCr)
    plot_line(A, B)
    plot_line(D, B)
    plot_line(D, C)
    plot_line(A, C)
    plot_line(P, C)
    plot_line(P, D)

    # Add coordinate and circle labels matching the problem diagram
    offset = 0.07 * CCr
    label_point(P, "P", dy=offset, va="bottom")
    label_point(A, "A", dx=-offset, dy=0.3 * offset, ha="right")
    label_point(B, "B", dx=offset, dy=0.3 * offset, ha="left")
    label_point(C, "C", dx=-offset, dy=-0.5 * offset, ha="right", va="top")
    label_point(D, "D", dx=offset, dy=-0.5 * offset, ha="left", va="top")
    label_point(E, "E", dx=-0.6 * offset, dy=-0.6 * offset, ha="right", va="top")
    label_point(F, "F", dx=0.6 * offset, dy=-0.6 * offset, ha="left", va="top")

    # Label the circle ω on the upper-left arc between A and P
    omega_angle = (theta_A + pi / 2) / 2
    omega_pos = ((CCr + offset) * cos(omega_angle), (CCr + offset) * sin(omega_angle))
    label_point(omega_pos, r"$\omega$", ha="right", va="bottom")

    # Display the computed products in the title to confirm they match
    plt.title(f"Radius = {CCr:0.3f}, EF*CD = {d1:0.3f}, AC*BD = {d2:0.3f}")
    plt.axis("equal")
    plt.axis("off")
    plt.pause(3)

plt.show()
