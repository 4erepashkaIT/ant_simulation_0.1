"""
Utility functions for the ant simulation.

This module contains helper functions used across the simulation,
following the DRY principle.
"""

import math
from typing import Tuple


def squared_distance(pos1: Tuple[float, float], pos2: Tuple[float, float]) -> float:
    """
    Calculate squared Euclidean distance between two points.

    Using squared distance avoids expensive sqrt operations when only
    comparing distances (e.g., checking if distance < threshold).

    Args:
        pos1: First position as (x, y) tuple
        pos2: Second position as (x, y) tuple

    Returns:
        Squared distance between the two points
    """
    return (pos1[0] - pos2[0]) ** 2 + (pos1[1] - pos2[1]) ** 2


def calculate_direction(
    from_x: float, from_y: float, to_x: float, to_y: float
) -> float:
    """
    Calculate the direction angle from one point to another.

    Args:
        from_x: X coordinate of the starting point
        from_y: Y coordinate of the starting point
        to_x: X coordinate of the target point
        to_y: Y coordinate of the target point

    Returns:
        Angle in radians from the starting point to the target point
    """
    return math.atan2(to_y - from_y, to_x - from_x)


def normalize_angle(angle: float) -> float:
    """
    Normalize an angle to the range [-π, π].

    Args:
        angle: Angle in radians

    Returns:
        Normalized angle in the range [-π, π]
    """
    while angle > math.pi:
        angle -= 2 * math.pi
    while angle < -math.pi:
        angle += 2 * math.pi
    return angle
