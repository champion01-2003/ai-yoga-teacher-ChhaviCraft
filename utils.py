import numpy as np

def calculate_angle(a, b, c):
    """
    Calculates the angle at point 'b' given points a, b, c.
    Points are typically [x, y] coordinates.
    """
    a = np.array(a) # First point (e.g., Hip)
    b = np.array(b) # Mid point (e.g., Knee)
    c = np.array(c) # End point (e.g., Ankle)

    # Calculate the angle using arctan2
    radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
    angle = np.abs(radians * 180.0 / np.pi)

    # Ensure the angle is within 0-180 degrees (standard human joint range)
    if angle > 180.0:
        angle = 360 - angle

    return angle