# =============================================================================
# Author:   Jim McCleery
# Date:     December 31, 2026
# Location: Kailua-Kona, HI
# Problem:  https://mathnet.mit.edu/explorer.html?p=chn_2009_2efc22
#
# Description:
#   Randomly generates an acute triangle ABC where line AD passes through the
#   circumcenter of triangle ABC. Constructs the circles with diameters BD and
#   CD, finds intersections X, P, Y, Q, drops perpendiculars AM and AN to lines
#   PX and QY, and verifies visually and numerically that triangle AMN is
#   similar to triangle ABC.
# =============================================================================

# Import math functions we need for geometry and trigonometry
from math import pi, sqrt, tan, acos, degrees
# Import random to generate random numbers for our triangle
from random import uniform
# Import NumPy (aliased as 'np') for creating smooth arrays of angles
import numpy as np
# Import Matplotlib's pyplot (aliased as 'plt') for drawing the diagram
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
# Helper Functions (Geometry & Plotting)
# -----------------------------------------------------------------------------
def distance(A, B):
    """Return the straight-line distance between two points A and B."""
    # Unpack each (x, y) tuple into separate variables
    x1, y1 = A
    x2, y2 = B
    # Apply the Pythagorean theorem
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


def circumcircle(A, B, C):
    """
    Find the unique circle passing through three points A, B, and C.
    Returns (center, radius, True) if successful, or ((0, 0), 0, False) if not.
    """
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    try:
        # Pre-calculate x^2 + y^2 for each point to keep the math clean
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

        # The radius is the distance from the center to any of the three points
        radius = distance(A, center)
        return center, radius, True

    # If the three points lie on a straight line, M11 is 0 (division by zero)
    except (ValueError, ZeroDivisionError):
        return (0, 0), 0, False


def intersection_of_lines(line1, line2):
    """
    Find the intersection of two lines written in slope-intercept form:
    y = m*x + b, passed as (m, b) tuples.
    Returns ((x, y), True) if they meet, or ((0, 0), False) if parallel.
    """
    m1, b1 = line1
    m2, b2 = line2

    # Parallel lines have the same slope and never cross
    if m1 == m2:
        return (0, 0), False

    # Set m1*x + b1 = m2*x + b2 and solve for x, then plug x back in to find y
    x = (b2 - b1) / (m1 - m2)
    y = m1 * x + b1
    return (x, y), True


def law_of_cosines(d1, d2, side):
    """
    Find the angle (in radians) opposite 'side' in a triangle with sides
    d1, d2, and side. Returns (angle, True) if successful.
    """
    try:
        cosine_value = (d1**2 + d2**2 - side**2) / (2 * d1 * d2)
        # Keep the value between -1 and 1 so tiny rounding errors don't crash acos()
        cosine_value = max(-1, min(1, cosine_value))
        return acos(cosine_value), True
    except (ValueError, ZeroDivisionError):
        return 0, False


def quadratic_equation(A, B, C):
    """
    Solve A*x^2 + B*x + C = 0.
    Returns (x1, x2, True) with x1 <= x2, or (0, 0, False) if no real solution.
    """
    try:
        discriminant = B**2 - 4 * A * C
        square_root = sqrt(discriminant)

        x1 = (-B - square_root) / (2 * A)
        x2 = (-B + square_root) / (2 * A)

        # Make sure x1 is always the smaller value
        if x1 > x2:
            x1, x2 = x2, x1

        return x1, x2, True
    except (ValueError, ZeroDivisionError):
        return 0, 0, False


def line_circle_intersection(C, radius, line):
    """
    Find where a line (m, b) crosses a circle centered at C with given radius.
    Returns (P1, P2, True) if they intersect, or ((0, 0), (0, 0), False) otherwise.
    """
    center_x, center_y = C
    m, b = line

    # Substituting y = m*x + b into the circle equation gives a quadratic equation
    A = 1 + m**2
    B = -2 * center_x + 2 * m * b - 2 * m * center_y
    C_value = center_x**2 + b**2 - 2 * b * center_y + center_y**2 - radius**2

    x1, x2, ok = quadratic_equation(A, B, C_value)
    if not ok:
        return (0, 0), (0, 0), False

    # Plug each x value back into y = m*x + b to get the matching y values
    P1 = (x1, m * x1 + b)
    P2 = (x2, m * x2 + b)
    return P1, P2, True


def random_acute_triangle():
    """Return three (x, y) vertices (B, C, A) forming a random acute triangle."""
    # Place B at (0, 0) and C at (1, 0), then pick A inside the valid acute region
    x = uniform(0.0, 1.0)
    min_y = sqrt(x * (1.0 - x))
    y = uniform(min_y, 1.0)

    # Re-roll if random rounding ever lands right on a boundary
    while not (0.0 < x < 1.0 and y * y > x * (1.0 - x)):
        x = uniform(0.0, 1.0)
        min_y = sqrt(x * (1.0 - x))
        y = uniform(min_y, 1.0)

    return (0.0, 0.0), (1.0, 0.0), (x, y)


def plot_circle(C, radius, start=0, stop=2 * pi):
    """Draw the outline of a circle centered at C with the given radius."""
    center_x, center_y = C
    # Generate 1,500 evenly spaced angles so the circle looks smooth
    angles = np.linspace(start, stop, 1500)
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y
    plt.plot(x_values, y_values)


def plot_line(A, B):
    """Draw a straight line segment connecting point A and point B."""
    plt.plot([A[0], B[0]], [A[1], B[1]])


def label_point(P, text, dx=0, dy=0):
    """
    Place a text label near point P.
    dx and dy nudge the label horizontally and vertically so it doesn't overlap lines.
    """
    plt.text(
        P[0] + dx,
        P[1] + dy,
        text,
        fontsize=11,
        ha="center",
        va="center",
    )


# -----------------------------------------------------------------------------
# Main Simulation Loop
# -----------------------------------------------------------------------------
for _ in range(100):
    # Clear the previous drawing from the Matplotlib window
    plt.cla()

    # Keep generating random acute triangles until line AD passes through the circumcenter
    while True:
        B, C, A = random_acute_triangle()
        CC, CCr, ok = circumcircle(A, B, C)
        if not ok:
            continue

        BC = distance(B, C)
        D = (uniform(0, BC), 0)

        # Skip if line AD would be vertical (prevents division by zero)
        if abs(A[0] - D[0]) < 1e-9:
            continue

        m = (A[1] - D[1]) / (A[0] - D[0])
        # Check how close the circumcenter CC is to line AD
        diff = abs(CC[1] - A[1] - m * (CC[0] - A[0]))
        if diff < 0.00001:
            break

    # Skip cases where A lies to the left of D so the diagram stays clean
    if A[0] < D[0]:
        continue

    AB = distance(A, B)
    AC = distance(A, C)
    CD = distance(C, D)

    # Circle 1 has diameter BD
    C1 = (D[0] / 2, 0)
    C1r = C1[0]

    # Circle 2 has diameter CD
    C2r = CD / 2
    C2 = (BC - C2r, 0)

    # Find X: intersection of Circle 1 and line AB (different from B)
    m = (A[1] - B[1]) / (A[0] - B[0])
    b = A[1] - m * A[0]
    _, X, ok = line_circle_intersection(C1, C1r, (m, b))
    if not ok:
        continue

    # Find P: intersection of Circle 1 and line AD (different from D)
    m = (A[1] - D[1]) / (A[0] - D[0])
    b = A[1] - m * A[0]
    P, _, ok = line_circle_intersection(C1, C1r, (m, b))
    if not ok:
        continue

    # Find Q: intersection of Circle 2 and line AD (different from D)
    _, Q, ok = line_circle_intersection(C2, C2r, (m, b))
    if not ok:
        continue

    # Find Y: intersection of Circle 2 and line AC (different from C)
    m = (A[1] - C[1]) / (A[0] - C[0])
    b = A[1] - m * A[0]
    Y, _, ok = line_circle_intersection(C2, C2r, (m, b))
    if not ok:
        continue

    # Find N: foot of the perpendicular from A to line QY
    m1 = (Q[1] - Y[1]) / (Q[0] - Y[0])
    if abs(m1) < 1e-9:
        continue
    b1 = Q[1] - m1 * Q[0]
    m2 = -1 / m1  # Perpendicular lines have negative reciprocal slopes
    b2 = A[1] - m2 * A[0]
    N, ok = intersection_of_lines((m1, b1), (m2, b2))
    if not ok or not (Q[0] < N[0] < Y[0]):
        continue

    # Find M: foot of the perpendicular from A to line PX
    DP = distance(D, P)
    PX = distance(P, X)
    DX = distance(D, X)
    DPX, _ = law_of_cosines(DP, PX, DX)

    DQ = distance(D, Q)
    CQ = distance(C, Q)
    CDQ, _ = law_of_cosines(CD, DQ, CQ)

    m1 = tan(DPX + CDQ)
    b1 = P[1] - m1 * P[0]
    m2 = tan(DPX + CDQ - 3 * pi / 2)
    b2 = A[1] - m2 * A[0]
    M, ok = intersection_of_lines((m1, b1), (m2, b2))
    if not ok:
        continue

    # Calculate the angles of triangle AMN
    AM = distance(A, M)
    MN = distance(M, N)
    AN = distance(A, N)
    AMN, _ = law_of_cosines(AM, MN, AN)
    ANM, _ = law_of_cosines(AN, MN, AM)
    MAN = pi - AMN - ANM

    # Calculate the angles of triangle ABC
    ABC, _ = law_of_cosines(AB, BC, AC)
    ACB, _ = law_of_cosines(AC, BC, AB)
    BAC = pi - ABC - ACB

    # Convert angles from radians to degrees and round to 2 decimal places
    AMN = round(degrees(AMN), 2)
    ANM = round(degrees(ANM), 2)
    MAN = round(degrees(MAN), 2)

    ABC = round(degrees(ABC), 2)
    ACB = round(degrees(ACB), 2)
    BAC = round(degrees(BAC), 2)

    # Draw the circles and line segments
    plot_circle(C1, C1r)
    plot_circle(C2, C2r)
    plot_line(A, P)
    plot_line(A, B)
    plot_line(B, C)
    plot_line(A, C)
    plot_line(Q, Y)
    plot_line(A, N)
    plot_line(A, M)
    plot_line(P, M)
    plot_line(M, N)

    # Add point labels matching the problem diagram (with slight offsets for readability)
    label_point(A, "A", dx=0.0, dy=0.04)
    label_point(B, "B", dx=-0.04, dy=-0.01)
    label_point(C, "C", dx=0.04, dy=-0.01)
    label_point(D, "D", dx=0.02, dy=-0.05)
    label_point(X, "X", dx=-0.04, dy=0.03)
    label_point(P, "P", dx=-0.03, dy=-0.05)
    label_point(Q, "Q", dx=-0.04, dy=0.02)
    label_point(Y, "Y", dx=0.04, dy=0.02)
    label_point(M, "M", dx=-0.04, dy=0.01)
    label_point(N, "N", dx=0.01, dy=0.04)

    # Display the angles in the title so we can verify similarity
    plt.title(
        f"Triangle AMN = {AMN}, {ANM}, {MAN} | "
        f"Triangle ABC = {ABC}, {ACB}, {BAC}"
    )
    plt.axis("equal")
    plt.axis("off")
    plt.pause(1)

plt.show()
