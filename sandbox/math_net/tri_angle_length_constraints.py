"""
Jim McCleery
November 28, 2026
Kailua-Kona, HI

https://mathnet.mit.edu/explorer.html?p=hkg_2023_a1c505
"""

# Import standard math functions needed for geometry calculations
from math import acos, cos, degrees, sin, sqrt
# Import uniform to pick random decimal numbers within a given range
from random import uniform
# Import Matplotlib's pyplot module (nicknamed 'plt') for drawing graphs
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
def circle_circle_intersections(C0, r0, C1, r1):
    """
    Find the two intersection points of two circles.

    Parameters:
        C0: center of the first circle as an (x, y) tuple
        r0: radius of the first circle
        C1: center of the second circle as an (x, y) tuple
        r1: radius of the second circle

    Returns:
        (P1, P2, True) if intersections exist, where P1 and P2 are (x, y) tuples.
        ((0, 0), (0, 0), False) if the circles do not intersect.
    """
    # Unpack each (x, y) tuple into separate variables for easier math
    x0, y0 = C0
    x1, y1 = C1

    # Use try/except to safely handle math errors (such as circles that don't touch)
    try:
        # Calculate the straight-line distance between the two circle centers
        d = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)

        # Find distance from C0 to the midpoint between the two intersections
        a = (r0**2 - r1**2 + d**2) / (2 * d)

        # Find perpendicular distance from that midpoint to either intersection
        h = sqrt(r0**2 - a**2)

        # Find the (x2, y2) coordinates of that midpoint
        x2 = x0 + a * (x1 - x0) / d
        y2 = y0 + a * (y1 - y0) / d

        # Move perpendicular to the center-to-center line by distance 'h' to get both points
        P1 = (
            x2 + h * (y1 - y0) / d,
            y2 - h * (x1 - x0) / d,
        )
        P2 = (
            x2 - h * (y1 - y0) / d,
            y2 + h * (x1 - x0) / d,
        )

        return P1, P2, True

    # Catch square root of a negative number (ValueError) or division by zero (ZeroDivisionError)
    except (ValueError, ZeroDivisionError):
        return (0, 0), (0, 0), False


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Return the straight-line distance between two points A and B.

    Parameters:
        A, B: points written as (x, y) tuples
    """
    # Unpack both (x, y) tuples into individual coordinates
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def law_of_cosines(d1, d2, side):
    """
    Find an angle of a triangle using the Law of Cosines: c^2 = a^2 + b^2 - 2ab*cos(C).
    The angle returned is opposite 'side'.

    Returns:
        (angle, True) if successful (angle is in radians)
        (0, False) if the side lengths cannot form a valid triangle
    """
    try:
        # Rearrange the Law of Cosines formula to solve for cos(angle)
        cosine_value = (d1**2 + d2**2 - side**2) / (2 * d1 * d2)

        # Tiny floating-point rounding errors can produce values like 1.0000000000000002.
        # Clamp the value between -1 and 1 so acos() does not crash.
        cosine_value = max(-1, min(1, cosine_value))

        # Inverse cosine (acos) converts the ratio back into an angle in radians
        angle = acos(cosine_value)

        return angle, True

    except (ValueError, ZeroDivisionError):
        return 0, False


# -----------------------------------------------------------------------------
def plot_line(A, B):
    """
    Draw a straight line segment between two points A and B.

    Parameters:
        A, B: endpoints written as (x, y) tuples
    """
    x1, y1 = A
    x2, y2 = B

    # plt.plot expects a list of x-values first, followed by a list of y-values
    plt.plot([x1, x2], [y1, y2])


# -----------------------------------------------------------------------------
def point_in_polygon(P, polygon):
    """
    Return True if point P lies inside a polygon using the ray-casting algorithm.
    Imagine shooting a horizontal laser beam to the right from point P and counting
    how many polygon edges it crosses (odd = inside, even = outside).

    Parameters:
        P: point written as (x, y)
        polygon: list of vertex tuples, such as [A, B, C]
    """
    x, y = P
    number_of_vertices = len(polygon)

    # Start assuming the point is outside; flip this True/False flag on each edge crossing
    inside = False

    # Start at the first vertex of the polygon
    x1, y1 = polygon[0]

    # Loop through every edge of the polygon
    for i in range(number_of_vertices + 1):
        # The modulo operator (%) wraps the index back to 0 at the end of the list
        x2, y2 = polygon[i % number_of_vertices]

        # Check if P's y-coordinate falls vertically between the edge's endpoints
        if min(y1, y2) < y <= max(y1, y2):
            # Check if P is to the left of the rightmost endpoint of the edge
            if x <= max(x1, x2):
                # Avoid horizontal edges (where y1 == y2)
                if y1 != y2:
                    # Find the x-coordinate where a horizontal ray from P hits this edge
                    x_intersection = (y - y1) * (x2 - x1) / (y2 - y1) + x1

                    # If the edge is vertical or the intersection is to the right of P, flip 'inside'
                    if x1 == x2 or x <= x_intersection:
                        inside = not inside

        # Move to the next edge
        x1, y1 = x2, y2

    return inside


# -----------------------------------------------------------------------------
# Main program: Solve the geometry problem by numerical search and plot the result
#
# Given from the problem:
#   - Triangle ABC with AC = sqrt(3) * AB and BC = 2
#   - Point D inside triangle ABC with angle BDC = 90 degrees, BD = 1, and angle DAC = 18 degrees
#   - Since triangle BDC is a right triangle with hypotenuse BC = 2 and leg BD = 1,
#     the Pythagorean theorem gives CD = sqrt(2^2 - 1^2) = sqrt(3).

BC = 2

# Repeat until we find a side length AB that makes angle DAC equal 18 degrees
while True:
    # Pick a random guess for the length of side AB between 1 and 10
    AB = uniform(1, 10)
    AC = AB * sqrt(3)

    # Triangle inequality check: the sum of any two sides must exceed the third side
    if (AB + BC <= AC) or (AB + AC <= BC) or (BC + AC <= AB):
        continue

    # Find angle CAB (called alpha here) using the Law of Cosines
    alpha, _ = law_of_cosines(AB, AC, BC)

    # Place point A at the origin (0, 0) and point B along the positive x-axis
    A = (0, 0)
    B = (AB, 0)
    # Use trigonometry (cosine and sine) to place point C at angle alpha from AB
    C = (AC * cos(alpha), AC * sin(alpha))

    # Point D is at distance sqrt(3) from C and distance 1 from B, so it lies
    # where a circle around C (radius sqrt(3)) intersects a circle around B (radius 1)
    D, _, ok = circle_circle_intersections(C, sqrt(3), B, 1)
    if not ok:
        continue

    # Make sure point D lies inside triangle ABC, as required by the problem
    if not point_in_polygon(D, [A, B, C]):
        continue

    # Calculate the lengths of segments AD and CD
    d1 = distance(A, D)
    d2 = distance(C, D)

    # Find angle DAC (called theta here) and convert it from radians to degrees
    theta, _ = law_of_cosines(d1, AC, d2)
    theta = degrees(theta)

    # Stop searching once angle DAC is within 0.0001 degrees of 18 degrees
    if abs(theta - 18) < 0.0001:
        break

# Angle DAB is the remaining part of angle CAB after subtracting angle DAC (18 degrees)
DAB = degrees(alpha) - 18

# Draw the outer triangle ABC
plot_line(A, B)
plot_line(C, B)
plot_line(A, C)

# Draw the three interior segments connecting D to each vertex
plot_line(A, D)
plot_line(B, D)
plot_line(C, D)

# Add coordinate labels (A, B, C, D) from the problem diagram next to each point
labels = {
    "A": (A, (-10, -12)),
    "B": (B, (6, -12)),
    "C": (C, (0, 8)),
    "D": (D, (6, -10)),
}

for name, (point, offset) in labels.items():
    # Plot a small dot at each vertex so the labeled coordinates stand out clearly
    plt.plot(point[0], point[1], "ko", markersize=4)
    # Place each text label slightly offset from its point so it doesn't overlap lines
    plt.annotate(
        name,
        xy=point,
        xytext=offset,
        textcoords="offset points",
        fontsize=12,
        fontweight="bold",
        ha="center",
    )

# Configure the chart title, keep x and y scales equal so angles look true, and hide axes
plt.title(f"The angle DAB = {DAB:0.3f} degrees.")
plt.axis("equal")
plt.axis("off")
plt.show()
