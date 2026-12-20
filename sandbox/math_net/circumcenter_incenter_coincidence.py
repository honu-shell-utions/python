# -----------------------------------------------------------------------------
# Jim McCleery
# December 19, 2026
# Kailua-Kona, HI
# https://mathnet.mit.edu/explorer.html?p=chn_2013_8991be
# -----------------------------------------------------------------------------

# Import standard math functions we need for geometry
from math import pi, sqrt, sin, cos, acos
# Import random number generation for creating random triangles
from random import uniform
# Import NumPy for smooth circle plotting and Matplotlib for drawing
import numpy as np
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
def circumcircle(A, B, C):
    """
    Find the unique circle passing through three points A, B, and C.

    Returns:
        (center, radius, True) if successful, where center is an (x, y) tuple.
        ((0, 0), 0, False) if the three points lie on a straight line.
    """
    # Unpack each (x, y) point tuple into separate variables
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    try:
        # Pre-calculate x^2 + y^2 for each point to simplify the formulas below
        s1 = x1**2 + y1**2
        s2 = x2**2 + y2**2
        s3 = x3**2 + y3**2

        # Compute determinants to solve for the circle's center
        M11 = x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3
        M12 = s1 * y2 + s2 * y3 + s3 * y1 - s2 * y1 - s3 * y2 - s1 * y3
        M13 = s1 * x2 + s2 * x3 + s3 * x1 - s2 * x1 - s3 * x2 - s1 * x3

        center_x = 0.5 * M12 / M11
        center_y = -0.5 * M13 / M11
        center = (center_x, center_y)

        # Every point on the circle is one radius away from the center
        radius = distance(A, center)
        return center, radius, True

    # If the three points are collinear, M11 is 0 and division fails
    except (ValueError, ZeroDivisionError):
        return (0, 0), 0, False


# -----------------------------------------------------------------------------
def distance(A, B):
    """Return the straight-line distance between two (x, y) points."""
    x1, y1 = A
    x2, y2 = B
    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def law_of_cosines(d1, d2, side):
    """
    Find an angle (in radians) of a triangle using the Law of Cosines.
    The returned angle is opposite 'side'.

    Returns:
        (angle, True) if successful, or (0, False) if the inputs are invalid.
    """
    try:
        cosine_value = (d1**2 + d2**2 - side**2) / (2 * d1 * d2)
        # Keep the value strictly between -1 and 1 to avoid rounding errors in acos()
        cosine_value = max(-1, min(1, cosine_value))
        return acos(cosine_value), True

    except (ValueError, ZeroDivisionError):
        return 0, False


# -----------------------------------------------------------------------------
def line_intersection_from_points(A, B, C, D):
    """
    Find where the line through A and B intersects the line through C and D.
    Note: This slope-based version does not handle vertical lines.
    """
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C
    x4, y4 = D

    try:
        # Rise over run gives the slope of each line
        slope1 = (y2 - y1) / (x2 - x1)
        slope2 = (y4 - y3) / (x4 - x3)

        # Solve for the x- and y-coordinates where the two lines meet
        x = (y1 - slope1 * x1 - y3 + slope2 * x3) / (slope2 - slope1)
        y = y1 + slope1 * (x - x1)
        return (x, y), True

    # Triggered if either line is vertical or the two lines are parallel
    except ZeroDivisionError:
        return (0, 0), False


# -----------------------------------------------------------------------------
def plot_circle(C, radius, start=0, stop=2 * pi, **kwargs):
    """Plot the outline of a circle centered at C with the given radius."""
    center_x, center_y = C
    # Create 1,500 evenly spaced angles so the circle looks smooth
    angles = np.linspace(start, stop, 1500)
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y
    plt.plot(x_values, y_values, **kwargs)


# -----------------------------------------------------------------------------
def plot_line(A, B, **kwargs):
    """Plot a straight line segment between points A and B."""
    x1, y1 = A
    x2, y2 = B
    plt.plot([x1, x2], [y1, y2], **kwargs)


# -----------------------------------------------------------------------------
def plot_point(A, **kwargs):
    """Plot a single point A as a circular dot."""
    x, y = A
    plt.plot(x, y, "o", **kwargs)


# -----------------------------------------------------------------------------
def label_point(P, text, dx=0.0, dy=0.0, **kwargs):
    """
    Place a text label near point P.
    dx and dy nudge the label slightly so it doesn't overlap the dot.
    """
    x, y = P
    plt.text(x + dx, y + dy, text, fontsize=11, **kwargs)


# -----------------------------------------------------------------------------
def random_acute_triangle():
    """Return three (x, y) vertices forming a random acute triangle."""
    x = uniform(0.0, 1.0)
    min_y = sqrt(x * (1.0 - x))
    y = uniform(min_y, 1.0)

    # Repeat if floating-point rounding hits a boundary (making it right/obtuse)
    while not (0.0 < x < 1.0 and y * y > x * (1.0 - x)):
        x = uniform(0.0, 1.0)
        min_y = sqrt(x * (1.0 - x))
        y = uniform(min_y, 1.0)

    return (0.0, 0.0), (1.0, 0.0), (x, y)


# -----------------------------------------------------------------------------
# Main loop: test random acute triangles until we find and plot valid examples
for _ in range(100):
    plt.cla()
    
    # Place B at (0, 0), C at (1, 0), and A above the x-axis
    B, C, A = random_acute_triangle()

    # Measure the three side lengths of triangle ABC
    AB = distance(A, B)
    BC = distance(B, C)
    AC = distance(A, C)

    # Problem condition 1: AB > AC
    if AC >= AB:
        continue

    # Problem conditions 2 & 3:
    # B, C, F, E are concyclic (triangle AEF ~ triangle ACB) AND BE + CF = BC
    k = (AB + AC - BC) / (AB + AC)
    AE = k * AC
    AF = k * AB
    BE = AB - AE
    CF = AC - AF

    # Ensure E lies strictly on segment AB and F lies strictly on segment AC
    if not (0 < BE < AB and 0 < CF < AC):
        continue

    # Calculate the interior angles of triangle ABC
    ABC, _ = law_of_cosines(BC, AB, AC)
    ACB, _ = law_of_cosines(BC, AC, AB)
    BAC = pi - ABC - ACB

    # Find coordinates of E (along AB) and F (along AC)
    E = (BE * cos(ABC), BE * sin(ABC))
    F = (BC + CF * cos(pi - ACB), CF * sin(pi - ACB))

    # Find D where the angle bisector of BAC meets side BC (using Law of Sines)
    ADB = pi - BAC / 2 - ABC
    BD = AB * sin(BAC / 2) / sin(ADB)
    D = (BD, 0)

    # Find the incenter I as the intersection of angle bisectors AD and BB'
    B_prime = (cos(ABC / 2), sin(ABC / 2))
    I, _ = line_intersection_from_points(B, B_prime, A, D)

    # Find the circumcenter (CC) and circumradius (CCr) of triangle DEF
    CC, CCr, ok = circumcircle(D, E, F)
    if not ok:
        continue

    # --- Drawing ---
    # Draw the circumcircle of triangle DEF
    plot_circle(CC, CCr, color="tab:blue", linewidth=1.2)

    # Draw triangle ABC and the angle bisector AD
    plot_line(A, B, color="black")
    plot_line(B, C, color="black")
    plot_line(A, C, color="black")
    plot_line(A, I, color="black", linestyle="--")
    plot_line(B, I, color="black", linestyle="--")
    plot_line(C, I, color="black", linestyle="--")

    # Draw triangle DEF
    plot_line(E, F, color="tab:green")
    plot_line(E, D, color="tab:green")
    plot_line(F, D, color="tab:green")

    # Plot the key points (I and CC will overlap at the same spot)
    plot_point(I, color="tab:red", markersize=8)
    plot_point(CC, color="tab:blue", markersize=4)

    # Add labels matching the diagram
    label_point(A, "A", dx=0.0, dy=0.03, ha="center")
    label_point(B, "B", dx=-0.04, dy=-0.04, ha="center")
    label_point(C, "C", dx=0.04, dy=-0.04, ha="center")
    label_point(D, "D", dx=0.0, dy=-0.05, ha="center")
    label_point(E, "E", dx=-0.04, dy=0.02, ha="right")
    label_point(F, "F", dx=0.03, dy=0.0, ha="left")
    label_point(I, "I = CC", dx=0.03, dy=0.03, ha="left", color="tab:red")

    # Keep x and y scales equal so circles look round, then hide axes
    plt.axis("equal")
    plt.axis("off")
    plt.pause(1)
plt.show()
