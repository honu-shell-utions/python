"""
Jim McCleery
November 30, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=arg_2023_ee22d8

Problem Statement:
Let ABC be an acute triangle. Denote by D, E, F the midpoints of sides
BC, CA, AB respectively. The circle intersects lines AB and AC again at P
and Q respectively. The line through P parallel to BC meets line DE at R,
and the line through Q parallel to BC meets line DF at S. The circumcircle
of DPR meets AB again at X, the circumcircle of DQS meets AC again at Y,
and those two circles meet again at Z. Prove that Z is the midpoint of XY.
"""

# Import standard math tools (pi for circles, sqrt for square roots)
from math import pi, sqrt
# Import uniform to pick random decimal numbers within a range
from random import uniform
# Import NumPy (nicknamed 'np') for fast math on lists/arrays of numbers
import numpy as np
# Import Matplotlib's pyplot (nicknamed 'plt') for drawing shapes and graphs
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
def circle_circle_intersections(C0, r0, C1, r1):
    """
    Find the two points where two circles cross each other.

    Parameters:
        C0, C1: (x, y) center points of the two circles
        r0, r1: radii (plural of radius) of the two circles

    Returns:
        (P1, P2, True) if the circles intersect, where P1 and P2 are (x, y) tuples.
        ((0, 0), (0, 0), False) if they do not intersect.
    """
    # Unpack the (x, y) center coordinates into separate variables
    x0, y0 = C0
    x1, y1 = C1

    # 'try/except' lets Python safely catch math errors (like circles that never touch)
    try:
        # Step 1: Find the straight-line distance between the two circle centers
        d = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)

        # Step 2: Find the distance from C0 to the point halfway between the intersections
        a = (r0**2 - r1**2 + d**2) / (2 * d)

        # Step 3: Find how far out (perpendicular) the intersections are from the center line
        h = sqrt(r0**2 - a**2)

        # Step 4: Find the (x2, y2) point on the line directly between the two intersections
        x2 = x0 + a * (x1 - x0) / d
        y2 = y0 + a * (y1 - y0) / d

        # Step 5: Step outward by distance 'h' in both directions to get P1 and P2
        P1 = (
            x2 + h * (y1 - y0) / d,
            y2 - h * (x1 - x0) / d,
        )
        P2 = (
            x2 - h * (y1 - y0) / d,
            y2 + h * (x1 - x0) / d,
        )

        return P1, P2, True

    # If the circles don't overlap (ValueError) or share the exact same center (ZeroDivisionError)
    except (ValueError, ZeroDivisionError):
        return (0, 0), (0, 0), False


# -----------------------------------------------------------------------------
def circumcircle(A, B, C):
    """
    Find the unique circle that passes through all three corners of triangle ABC.

    Parameters:
        A, B, C: three points written as (x, y) tuples

    Returns:
        (center, radius, True) if a circle exists.
        ((0, 0), 0, False) if the three points lie on a single straight line.
    """
    # Unpack all three (x, y) points
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C

    try:
        # Pre-calculate x^2 + y^2 for each point to keep the formulas below clean
        s1 = x1**2 + y1**2
        s2 = x2**2 + y2**2
        s3 = x3**2 + y3**2

        # Use matrix determinants to solve for the circle's center
        M11 = x1 * y2 + x2 * y3 + x3 * y1 - x2 * y1 - x3 * y2 - x1 * y3
        M12 = s1 * y2 + s2 * y3 + s3 * y1 - s2 * y1 - s3 * y2 - s1 * y3
        M13 = s1 * x2 + s2 * x3 + s3 * x1 - s2 * x1 - s3 * x2 - s1 * x3

        center_x = 0.5 * M12 / M11
        center_y = -0.5 * M13 / M11
        center = (center_x, center_y)

        # Since point A lies on the edge of the circle, the radius is the distance from center to A
        radius = distance(A, center)

        return center, radius, True

    # If the three points are in a straight line, M11 equals 0 and causes division by zero
    except (ValueError, ZeroDivisionError):
        return (0, 0), 0, False


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Calculate the straight-line distance between two points A and B.

    Parameters:
        A, B: points written as (x, y) tuples
    """
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: c = sqrt(a^2 + b^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def line_circle_intersection(C, radius, line):
    """
    Find the two points where a straight line crosses a circle.

    Parameters:
        C: (x, y) center of the circle
        radius: radius of the circle
        line: tuple (m, b) representing the line equation y = m*x + b

    Returns:
        (P1, P2, True) if the line crosses the circle.
        ((0, 0), (0, 0), False) if the line misses the circle.
    """
    center_x, center_y = C
    m, b = line

    # Plugging y = m*x + b into the circle equation gives a quadratic equation:
    # A*x^2 + B*x + C_value = 0
    A = 1 + m**2
    B = -2 * center_x + 2 * m * b - 2 * m * center_y
    C_value = center_x**2 + b**2 - 2 * b * center_y + center_y**2 - radius**2

    # Solve the quadratic equation to get the two x-coordinates
    x1, x2, ok = quadratic_equation(A, B, C_value)

    # If 'ok' is False, the line never touches the circle
    if not ok:
        return (0, 0), (0, 0), False

    # Plug each x-value back into y = m*x + b to find its matching y-value
    y1 = m * x1 + b
    y2 = m * x2 + b

    return (x1, y1), (x2, y2), True


# -----------------------------------------------------------------------------
def line_intersection_from_points(A, B, C, D):
    """
    Find where two infinite lines cross.
    Line 1 passes through points A and B; Line 2 passes through points C and D.

    Parameters:
        A, B, C, D: points written as (x, y) tuples

    Returns:
        (P, True) where P is the (x, y) crossing point, or ((0, 0), False) if parallel.
    """
    x1, y1 = A
    x2, y2 = B
    x3, y3 = C
    x4, y4 = D

    try:
        # Calculate the slope (rise over run) for each line
        slope1 = (y2 - y1) / (x2 - x1)
        slope2 = (y4 - y3) / (x4 - x3)

        # Solve for the x-coordinate where both lines have the exact same height (y)
        x = (y1 - slope1 * x1 - y3 + slope2 * x3) / (slope2 - slope1)

        # Plug x into Line 1's equation to get the y-coordinate
        y = y1 + slope1 * (x - x1)

        return (x, y), True

    # Occurs if a line is perfectly vertical (x2 == x1) or if lines are parallel (slope1 == slope2)
    except ZeroDivisionError:
        return (0, 0), False


# -----------------------------------------------------------------------------
def mid_point(A, B):
    """
    Find the exact halfway point (midpoint) between points A and B.

    Parameters:
        A, B: points written as (x, y) tuples
    """
    x1, y1 = A
    x2, y2 = B

    # Average the x-coordinates and average the y-coordinates
    return ((x1 + x2) / 2, (y1 + y2) / 2)


# -----------------------------------------------------------------------------
def plot_circle(C, radius, start=0, stop=2 * pi):
    """
    Draw the outline of a circle on the Matplotlib canvas.

    Parameters:
        C: (x, y) center of the circle
        radius: radius of the circle
        start, stop: start and end angles in radians (0 to 2*pi draws a full circle)
    """
    center_x, center_y = C

    # Generate 1,500 evenly spaced angles around the circle so the curve looks smooth
    angles = np.linspace(start, stop, 1500)

    # Convert each angle into (x, y) coordinates on the circle's edge
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    plt.plot(x_values, y_values)


# -----------------------------------------------------------------------------
def plot_line(A, B):
    """
    Draw a straight line segment connecting point A and point B.

    Parameters:
        A, B: endpoints written as (x, y) tuples
    """
    x1, y1 = A
    x2, y2 = B

    # plt.plot expects a list of x-values first, then a list of y-values
    plt.plot([x1, x2], [y1, y2])


# -----------------------------------------------------------------------------
def plot_point(A, label=""):
    """
    Draw a dot at point A and optionally display a text label next to it.

    Parameters:
        A: point written as (x, y)
        label: text string to display next to the dot (e.g., "A" or "Z")
    """
    x, y = A

    # 'o' draws a circular dot marker at (x, y)
    plt.plot(x, y, "o")

    # If a label was provided, place it slightly offset from the dot so they don't overlap
    if label:
        plt.annotate(
            label,
            xy=(x, y),
            xytext=(5, 5),               # Shift label 5 points right and 5 points up
            textcoords="offset points",
            fontsize=10,
            fontweight="bold",
        )


# -----------------------------------------------------------------------------
def quadratic_equation(A, B, C):
    """
    Solve the quadratic equation A*x^2 + B*x + C = 0 using the quadratic formula.

    Returns:
        (x1, x2, True) with x1 <= x2 if real solutions exist.
        (0, 0, False) if there are no real solutions.
    """
    try:
        # Calculate the discriminant (the expression inside the square root)
        discriminant = B**2 - 4 * A * C

        # If discriminant is negative, sqrt() raises a ValueError
        square_root = sqrt(discriminant)

        # Compute both solutions
        x1 = (-B - square_root) / (2 * A)
        x2 = (-B + square_root) / (2 * A)

        # Swap them if needed so x1 is always the smaller value
        if x1 > x2:
            x1, x2 = x2, x1

        return x1, x2, True

    except (ValueError, ZeroDivisionError):
        return 0, 0, False


# -----------------------------------------------------------------------------
def random_acute_triangle():
    """
    Generate three random vertices for an acute triangle (all angles < 90 degrees).
    Two vertices are fixed at (0, 0) and (1, 0), and the third (x, y) is chosen
    above the semicircle of diameter 1 so the angle at (x, y) is guaranteed acute.
    """
    x = uniform(0.0, 1.0)
    min_y = sqrt(x * (1.0 - x))
    y = uniform(min_y, 1.0)

    # Re-roll if random rounding ever lands right on a boundary
    while not (0.0 < x < 1.0 and y * y > x * (1.0 - x)):
        x = uniform(0.0, 1.0)
        min_y = sqrt(x * (1.0 - x))
        y = uniform(min_y, 1.0)

    return (0.0, 0.0), (1.0, 0.0), (x, y)


# -----------------------------------------------------------------------------
# Main Simulation Loop: Run 100 random trials to visually verify the theorem
for _ in range(100):
    # clear the plot
    plt.cla()
    
    # 1. Create a random acute triangle ABC (note: B and C lie along the horizontal bottom)
    B, C, A = random_acute_triangle()

    # 2. Find the midpoints D, E, and F of sides BC, CA, and AB
    D = mid_point(B, C)
    E = mid_point(A, C)
    F = mid_point(A, B)

    # 3. Construct the circle with diameter AD (center c1, radius r1)
    r1 = distance(A, D) / 2
    c1 = mid_point(A, D)

    # 4. Find P where the circle crosses line AB again
    m_ab = (A[1] - B[1]) / (A[0] - B[0])  # Slope of line AB
    b_ab = B[1] - m_ab * B[0]             # y-intercept of line AB
    P, _, _ = line_circle_intersection(c1, r1, (m_ab, b_ab))

    # 5. Find Q where the circle crosses line AC again
    m_ac = (A[1] - C[1]) / (A[0] - C[0])  # Slope of line AC
    b_ac = C[1] - m_ac * C[0]             # y-intercept of line AC
    _, Q, _ = line_circle_intersection(c1, r1, (m_ac, b_ac))

    # 6. Find R and S using horizontal lines parallel to BC (same y-coordinate)
    S, _ = line_intersection_from_points(F, D, Q, (Q[0] + 1, Q[1]))
    R, _ = line_intersection_from_points(E, D, P, (P[0] + 1, P[1]))

    # 7. Find the circumcircles of triangles DPR and DQS
    c2, r2, _ = circumcircle(P, D, R)
    c3, r3, _ = circumcircle(D, Q, S)

    # 8. Find X (where circle DPR meets AB again) and Y (where circle DQS meets AC again)
    _, X, _ = line_circle_intersection(c2, r2, (m_ab, b_ab))
    Y, _, _ = line_circle_intersection(c3, r3, (m_ac, b_ac))

    # 9. Find Z, the second intersection point of the two circumcircles
    _, Z, _ = circle_circle_intersections(c2, r2, c3, r3)

    # 10. Calculate the midpoint of segment XY to compare it against point Z
    MP = mid_point(X, Y)

    # 11. Plot and label every point from the problem diagram
    points = {
        "A": A, "B": B, "C": C,
        "D": D, "E": E, "F": F,
        "P": P, "Q": Q, "R": R, "S": S,
        "X": X, "Y": Y, "Z": Z,
    }
    for name, coords in points.items():
        plot_point(coords, label=name)

    # 12. Draw the triangle sides and construction segments
    plot_line(A, B)
    plot_line(B, C)
    plot_line(A, C)
    plot_line(P, R)
    plot_line(E, D)
    plot_line(Q, S)
    plot_line(F, D)

    # 13. Draw the three circles
    plot_circle(c1, r1)
    plot_circle(c2, r2)
    plot_circle(c3, r3)

    # 14. Format the figure title and display the plot
    plt.title(
        f"The coordinates of Z are ({Z[0]:0.2f}, {Z[1]:0.2f}),\n"
        f"the midpoint of XY is ({MP[0]:0.2f}, {MP[1]:0.2f})."
    )
    plt.axis("equal")  # Keep x and y scales equal so circles don't look stretched
    plt.axis("off")    # Hide the outer axes box and tick marks
    plt.pause(1)       # pause for 1 second
plt.show()
