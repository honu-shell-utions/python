# -----------------------------------------------------------------------------
# Jim McCleery
# December 28, 2026
# Kailua-Kona, HI
#
# https://mathnet.mit.edu/explorer.html?p=chn_2011_bd76c5
# -----------------------------------------------------------------------------

# Import only the specific math functions and constants we need
from math import pi, sqrt, sin, cos, acos, degrees
# Import uniform to pick random decimal numbers within a range
from random import uniform
# Import NumPy (nicknamed 'np') for creating smooth arrays of numbers
import numpy as np
# Import Matplotlib's pyplot (nicknamed 'plt') for drawing and plotting
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------------
def distance(A, B):
    """
    Return the straight-line distance between two points.

    Parameters:
        A, B: points written as (x, y) tuples
    """
    # Unpack the (x, y) tuples into separate variables
    x1, y1 = A
    x2, y2 = B

    # Apply the Pythagorean theorem: sqrt((dx)^2 + (dy)^2)
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


# -----------------------------------------------------------------------------
def mid_point(A, B):
    """
    Return the midpoint halfway between two points A and B.

    Parameters:
        A, B: points written as (x, y) tuples
    """
    x1, y1 = A
    x2, y2 = B

    # Average the x-coordinates and average the y-coordinates
    return ((x1 + x2) / 2, (y1 + y2) / 2)


# -----------------------------------------------------------------------------
def law_of_cosines(d1, d2, side):
    """
    Find an angle of a triangle using the Law of Cosines:
        c^2 = a^2 + b^2 - 2ab * cos(C)
    The returned angle is opposite 'side' and is measured in radians.

    Returns:
        (angle, True) if successful
        (0, False) if the inputs cannot form a valid angle
    """
    try:
        # Rearrange the formula to solve for cos(angle)
        cosine_value = (d1**2 + d2**2 - side**2) / (2 * d1 * d2)

        # Tiny computer rounding errors can produce values like 1.0000000000000002.
        # Clamp the value between -1 and 1 so acos() does not crash.
        cosine_value = max(-1, min(1, cosine_value))

        # acos() (inverse cosine) converts the ratio into an angle in radians
        angle = acos(cosine_value)
        return angle, True

    # Catch errors such as dividing by zero or invalid side lengths
    except (ValueError, ZeroDivisionError):
        return 0, False


# -----------------------------------------------------------------------------
def plot_circle(C, radius, start=0, stop=2 * pi):
    """
    Plot the outline of a circle or circular arc.

    Parameters:
        C: center written as (x, y)
        radius: radius of the circle
        start, stop: starting and ending angles in radians
    """
    center_x, center_y = C

    # Create 1,500 evenly spaced angles so the circle looks smooth
    angles = np.linspace(start, stop, 1500)

    # Convert polar coordinates (radius, angle) to Cartesian (x, y) points
    x_values = radius * np.cos(angles) + center_x
    y_values = radius * np.sin(angles) + center_y

    plt.plot(x_values, y_values, color="black")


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
    plt.plot([x1, x2], [y1, y2], color="black")


# -----------------------------------------------------------------------------
def label_point(point, label, offset=(0, 0), ha="center", va="center"):
    """
    Place a text label near a given (x, y) coordinate on the plot.

    Parameters:
        point: the (x, y) tuple of the point
        label: text string to display (e.g., "A")
        offset: (dx, dy) shift so the text does not sit on top of the lines
        ha, va: horizontal and vertical text alignment
    """
    x, y = point
    dx, dy = offset
    plt.text(x + dx, y + dy, label, fontsize=12, style="italic", ha=ha, va=va)


# -----------------------------------------------------------------------------
# Main program
# -----------------------------------------------------------------------------
O = (0, 0)  # Center of the circle
r = 1       # Radius of the circle

# Repeat the search and plot 50 different valid configurations
for _ in range(50):
    # Clear the previous drawing from the window
    plt.cla()

    # Keep generating random points A, B, C, D on the circle until
    # angle BPA and angle DPA are virtually equal
    while True:
        # Place each vertex at an angle around the circle, matching Fig. 1.1
        theta_A = pi
        A = (r * cos(theta_A), r * sin(theta_A))

        theta_B = uniform(pi * 1.1, 3 * pi / 2)
        B = (r * cos(theta_B), r * sin(theta_B))

        theta_C = uniform(3 * pi / 2, 11 * pi / 6)
        C = (r * cos(theta_C), r * sin(theta_C))

        theta_D = uniform(pi / 2, 3 * pi / 4)
        D = (r * cos(theta_D), r * sin(theta_D))

        # Find the midpoints of diagonals AC and BD
        P = mid_point(A, C)
        Q = mid_point(B, D)

        # Measure side lengths needed to calculate angle BPA
        AP = distance(A, P)
        BP = distance(P, B)
        AB = distance(A, B)
        BPA, _ = law_of_cosines(AP, BP, AB)

        # Measure side lengths needed to calculate angle DPA
        DP = distance(D, P)
        AD = distance(A, D)
        DPA, _ = law_of_cosines(DP, AP, AD)

        # Accept this configuration if angle BPA and angle DPA match closely
        if abs(BPA - DPA) < 0.00001:
            break

    # Calculate the two angles we want to compare: AQB and CQB
    AQ = distance(A, Q)
    BQ = distance(Q, B)
    AQB, _ = law_of_cosines(AQ, BQ, AB)

    CQ = distance(C, Q)
    BC = distance(B, C)
    CQB, _ = law_of_cosines(CQ, BQ, BC)

    # Draw the circle
    plot_circle(O, r)

    # Draw the quadrilateral ABCD and its two diagonals (AC, BD)
    plot_line(A, B)
    plot_line(C, B)
    plot_line(C, D)
    plot_line(A, D)
    plot_line(B, D)
    plot_line(A, C)

    # Draw the segments connecting the vertices to midpoints P and Q
    plot_line(B, P)
    plot_line(D, P)
    plot_line(A, Q)
    plot_line(Q, C)

    # Add coordinate labels matching Fig. 1.1 with small offsets for readability
    label_point(A, "A", offset=(-0.09, 0.0), ha="right")
    label_point(B, "B", offset=(-0.06, -0.09), ha="right", va="top")
    label_point(C, "C", offset=(0.06, -0.08), ha="left", va="top")
    label_point(D, "D", offset=(0.0, 0.09), va="bottom")
    label_point(P, "P", offset=(0.0, -0.10), va="top")
    label_point(Q, "Q", offset=(-0.06, 0.08), ha="right", va="bottom")

    # Display the measured angles in the title (converted from radians to degrees)
    plt.title(
        f"Angle AQB = {degrees(AQB):0.2f} degrees, "
        f"angle CQB = {degrees(CQB):0.2f} degrees."
    )

    # Keep x and y scales equal so the circle is not stretched into an oval
    plt.axis("equal")
    # Hide the x and y axes and border
    plt.axis("off")
    # Pause for 3 seconds so you can inspect the drawing before the next one
    plt.pause(3)

# Keep the final plot window open when the loop finishes
plt.show()
