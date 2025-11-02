"""
Food entity for the ant simulation.

This module defines the Food class representing food sources that
ants can collect and bring back to the anthill.
"""

import pygame

from src.config import CONFIG


class Food:
    """
    Represents a food particle in the simulation.

    Food is spawned in clusters and can be collected by ants.
    Each food particle is a simple point with a position.

    Attributes:
        x: X coordinate of the food
        y: Y coordinate of the food
    """

    def __init__(self, x: int, y: int) -> None:
        """
        Initialize a food particle.

        Args:
            x: X coordinate
            y: Y coordinate
        """
        self.x = x
        self.y = y

    def draw(self, surface: pygame.Surface) -> None:
        """
        Render the food particle on the given surface.

        Args:
            surface: Pygame surface to draw on
        """
        pygame.draw.circle(
            surface,
            CONFIG.colors.RED.as_tuple(),
            (self.x, self.y),
            CONFIG.food.RADIUS
        )

    def __hash__(self) -> int:
        """
        Make Food hashable for use in sets.

        Returns:
            Hash based on id for uniqueness
        """
        return id(self)

    def __eq__(self, other: object) -> bool:
        """
        Check equality based on object identity.

        Args:
            other: Object to compare with

        Returns:
            True if objects are the same instance
        """
        return self is other
