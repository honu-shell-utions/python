# -----------------------------------------------------------------------------
# Jim McCleery
# December 26, 2026
# Kailua-Kona, HI
#
# https://mathnet.mit.edu/explorer.html?p=chn_2011_814a14
#
# Problem Summary (from Bian Hongping):
# Circle O is the excircle of triangle ABC, touching side BC at point M.
# Points D and E lie on segments AB and AC so that DE is parallel to BC.
# Circle O1 is the incircle of triangle ADE, tangent to side DE at point N.
# Lines O1B and DO intersect at F, and lines O1C and EO intersect at G.
# This program randomly generates valid diagrams to visually verify that
# segment MN cuts segment FG exactly in half (GP = FP).
# -----------------------------------------------------------------------------

# Import standard math functions and constants for geometry calculations
from math import pi, sqrt, sin, cos, acos, atan
# Import uniform to pick random decimal numbers within a range
from random import uniform
# Import NumPy (nicknamed 'np') for creating smooth lists of numbers for circles
import numpy as np
# Import Matplotlib's pyplot module (nicknamed 'plt') for drawing the graph
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Calculate the straight-line distance between two points A and B.
    Each point is a tuple (x, y).
    """
    # Unpack each (x, y) tuple into separate variables
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def quadratic_equation(A, B, C):
    """
    Solve the quadratic equation: A*x^2 + B*x + C = 0.
    Returns (x1, x2, True) if real solutions exist, or (0, 0, False) if not.
    """
    try:
        # Compute the discriminant (the value inside the square root)
        discriminant = B**2 - 4 * A * C
        square_root = sqrt(discriminant)

        # Apply the quadratic formula to get both possible x-values
        x1 = (-B - square_root) / (2 * A)
        x2 = (-B + square_root) / (2 * A)

        # Make sure x1 is always the smaller of the two answers
        if x1 > x2:
            x1, x2 = x2, x1

        return x1, x2, True

    # Catch impossible square roots (no real solution) or dividing by zero
    except (ValueError, ZeroDivisionError):
        return 0, 0, False


# -----------------------------------------------------------------------------
def excircle(B, C, A):
    """
    Find the excircle opposite vertex A of triangle ABC.
    The excircle sits outside the triangle and touches side BC and the
    extended lines AB and AC.
    Returns (center, radius).
    """
    x_B, y_B = B
    x_C, y_C = C
    x_A, y_A = A

    # Calculate each side length (named after the vertex opposite it)
    b = distance(C, A)
    c = distance(B, A)
    a = distance(B, C)

    # Calculate the excenter coordinates using a weighted average of the vertices
    denominator = b + c - a
    x = (b * x_B + c * x_C - a * x_A) / denominator
    y = (b * y_B + c * y_C - a * y_A) / denominator

    # The radius is the perpendicular distance from the excenter to side BC
    dx = x_C - x_B
    dy = y_C - y_B
    radius = abs(dx * (y - y_B) - dy * (x - x_B)) / a

    return (x, y), radius


# -----------------------------------------------------------------------------
def incircle(A, B, C):
    """
    Find the incircle of triangle ABC (the largest circle that fits inside,
    touching all three sides).
    Returns (center, radius).
    """
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    # Measure the three side lengths
    a = distance(B, C)
    b = distance(A, C)
    c = distance(A, B)

    # Find the semiperimeter (half of the triangle's perimeter)
    s = (a + b + c) / 2

    # Use Heron's formula to calculate the triangle's area
    area = sqrt(s * (s - a) * (s - b) * (s - c))

    # Inradius equals area divided by semiperimeter
    radius = area / s

    # Compute the incenter as a weighted average of the three corners
    center_x = (a * x1 + b * x2 + c * x3) / (a + b + c)
    center_y = (a * y1 + b * y2 + c * y3) / (a + b + c)

    return (center_x, center_y), radius


# -----------------------------------------------------------------------------
def law_of_cosines(d1, d2, side):
    """
    Find the angle (in radians) opposite 'side' in a triangle with side
    lengths d1, d2, and side.
    Returns (angle, True) if successful, or (0, False) otherwise.
    """
    try:
        cosine_value = (d1**2 + d2**2 - side**2) / (2 * d1 * d2)

        # Keep the value strictly between -1 and 1 to prevent rounding errors in acos()
        cosine_value = max(-1, min(1, cosine_value))

        angle = acos(cosine_value)
        return angle, True

    except (ValueError, ZeroDivisionError):
        return 0, False


# -----------------------------------------------------------------------------
def line_circle_intersection(C, radius, line):
    """
    Find where a line y = m*x + b intersects a circle centered at C.
    'line' is a tuple (m, b).
    Returns (P1, P2, True) if they meet, or ((0, 0), (0, 0), False) if not.
    """
    center_x, center_y = C
    m, b = line

    # Combine the line and circle equations into a quadratic: A*x^2 + B*x + C_val = 0
    A = 1 + m**2
    B = -2 * center_x + 2 * m * b - 2 * m * center_y
    C_val = center_x**2 + b**2 - 2 * b * center_y + center_y**2 - radius**2

    # Solve for the x-coordinates where the line touches or crosses the circle
    x1, x2, ok = quadratic_equation(A, B, C_val)

    if not ok:
        return (0, 0), (0, 0), False

    # Plug each x back into y = m*x + b to get the matching y-coordinates
    P1 = (x1, m * x1 + b)
    P2 = (x2, m * x2 + b)

    return P1, P2, True


# -----------------------------------------------------------------------------
def line_intersection_from_points(A, B, C, D):
    """
    Find where the line through A and B intersects the line through C and D.
    Returns (point, True) if they intersect, or ((0, 0), False) if parallel
    or vertical.
    """
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C
    x4, y4 = D

    try:
        # Compute slope (rise over run) for both lines
        slope1 = (y2 - y1) / (x2 - x1)
        slope2 = (y4 - y3) / (x4 - x3)

        # Solve for the x-coordinate where both lines meet
        x = (y1 - slope1 * x1 - y3 + slope2 * x3) / (slope2 - slope1)
        # Plug x into the first line's equation to find y
        y = y1 + slope1 * (x - x1)

        return (x, y), True

    except ZeroDivisionError:
        return (0, 0), False


# -----------------------------------------------------------------------------
def random_acute_triangle():
    """
    Generate three (x, y) vertices of a random acute triangle (all angles < 90°).
    Vertex A is fixed at (0, 0) and vertex B is fixed at (1, 0).
    """
    x = uniform(0.0, 1.0)
    min_y = sqrt(x * (1.0 - x))
    y = uniform(min_y, 1.0)

    # Repeat if random rounding accidentally lands on the boundary
    while not (0.0 < x < 1.0 and y * y > x * (1.0 - x)):
        x = uniform(0.0, 1.0)
        min_y = sqrt(x * (1.0 - x))
        y = uniform(min_y, 1.0)

    return (0.0, 0.0), (1.0, 0.0), (x, y)


# -----------------------------------------------------------------------------
def plot_circle(C, radius, start=0, stop=2 * pi):
    """Draw the outline of a circle centered at C with the given radius."""
    center_x, center_y = C

    # Create 1,500 evenly spaced angles so the circle looks smooth
    angles = np.linspace(start, stop, 1500)

    # Convert angles and radius into (x, y) points around the circle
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
def plot_point(P):
    """Draw a single dot at point P."""
    x, y = P
    plt.plot(x, y, "o")


# -----------------------------------------------------------------------------
def label_point(P, text, dx=0.0, dy=0.0):
    """
    Place a text label near point P.
    dx and dy slightly nudge the label left/right or up/down so it
    doesn't sit directly on top of a line or dot.
    """
    x, y = P
    plt.text(x + dx, y + dy, text, fontsize=11, ha="center", va="center")


# -----------------------------------------------------------------------------
# Main loop: generate and display random examples of the geometry problem
# -----------------------------------------------------------------------------
for _ in range(1000):
    # Clear the previous drawing before starting a new one
    plt.cla()

    # Step 1: Create a random acute triangle ABC and its excircle O
    A, B, C = random_acute_triangle()
    O, r = excircle(B, C, A)

    AB = distance(A, B)
    BC = distance(B, C)
    AC = distance(A, C)

    # Calculate angle A; skip very narrow triangles so the picture stays readable
    alpha, _ = law_of_cosines(AB, AC, BC)
    if alpha < pi / 6:
        continue

    # Step 2: Find point M where excircle O touches side BC
    m = (C[1] - B[1]) / (C[0] - B[0])  # Slope of line BC
    b = B[1] - m * B[0]                # y-intercept of line BC
    M, _, _ = line_circle_intersection(O, r, (m, b))

    # Step 3: Find point D where line MO intersects line AB
    D, _ = line_intersection_from_points(A, B, M, O)
    if D[0] <= 0:
        continue

    # Step 4: Draw line DE parallel to BC and find where it meets AC at point E
    theta = atan(m)
    D_prime = (D[0] + cos(theta), D[1] + sin(theta))
    E, _ = line_intersection_from_points(A, C, D, D_prime)

    # Step 5: Find the incircle O1 of triangle ADE
    O1, r1 = incircle(A, D, E)

    # Skip diagrams where circle O is more than 6x larger than circle O1
    if r / r1 > 6:
        continue

    # Step 6: Find intersection points G (O1C with EO) and F (O1B with DO)
    G, _ = line_intersection_from_points(O1, C, E, O)
    F, _ = line_intersection_from_points(O1, B, D, O)

    # Step 7: Find point N where incircle O1 touches side DE
    b_DE = D[1] - m * D[0]
    N, _, _ = line_circle_intersection(O1, r1, (m, b_DE))
    if N == (0, 0):
        continue

    # Step 8: Find point P where MN intersects FG, and compare GP with FP
    P, _ = line_intersection_from_points(N, M, G, F)
    GP = distance(G, P)
    FP = distance(F, P)

    # Draw the point P, circles, and all construction lines
    plot_point(P)
    plot_line(A, (B[0] * 3, B[1]))
    plot_line(B, C)
    plot_line(A, (3 * AC * cos(alpha), 3 * AC * sin(alpha)))
    plot_circle(O, r)
    plot_circle(O1, r1)
    plot_line(O, D)
    plot_line(D, E)
    plot_line(O1, B)
    plot_line(O1, C)
    plot_line(E, O)
    plot_line(F, G)
    plot_line(M, N)

    # Add coordinate labels matching the problem diagram
    offset = 0.08
    label_point(A, "A", dx=-offset, dy=0)
    label_point(B, "B", dx=0, dy=-offset)
    label_point(C, "C", dx=0, dy=offset)
    label_point(D, "D", dx=0, dy=-offset)
    label_point(E, "E", dx=-offset / 2, dy=offset)
    label_point(F, "F", dx=-offset / 2, dy=-offset / 2)
    label_point(G, "G", dx=offset / 2, dy=offset / 2)
    label_point(M, "M", dx=offset, dy=-offset / 2)
    label_point(N, "N", dx=offset / 2, dy=offset / 2)
    label_point(O, "O", dx=offset, dy=0)
    label_point(O1, r"$O_1$", dx=-offset / 2, dy=0)
    label_point(P, "P", dx=offset / 2, dy=offset / 2)

    # Display the measured lengths in the title to verify GP == FP
    plt.title(f"GP = {GP:0.3f}, FP = {FP:0.3f}")
    plt.axis("equal")
    plt.axis("off")
    plt.pause(1)

plt.show()
