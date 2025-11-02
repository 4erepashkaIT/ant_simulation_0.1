"""
Pheromone entity for the ant simulation.

This module defines the Pheromone class representing chemical trails
left by ants that guide other ants to food sources.
"""

import pygame

from src.config import CONFIG


class Pheromone:
    """
    Represents a pheromone trail marker in the simulation.

    Pheromones are chemical signals left by ants carrying food back to
    the anthill. They decay over time and help other ants find food sources
    through a process called stigmergy.

    Attributes:
        x: X coordinate of the pheromone
        y: Y coordinate of the pheromone
        strength: Current strength of the pheromone (decreases over time)
    """

    def __init__(self, x: int, y: int) -> None:
        """
        Initialize a pheromone marker.

        Args:
            x: X coordinate
            y: Y coordinate
        """
        self.x = x
        self.y = y
        self.strength = CONFIG.pheromone.INITIAL_STRENGTH

    def decay(self) -> None:
        """
        Decrease the pheromone strength over time.

        The pheromone will eventually fade to zero and should be removed
        from the simulation.
        """
        if self.strength > 0:
            self.strength -= CONFIG.pheromone.DECAY_RATE

    def is_expired(self) -> bool:
        """
        Check if the pheromone has completely decayed.

        Returns:
            True if strength is zero or less, False otherwise
        """
        return self.strength <= 0

    def draw(self, surface: pygame.Surface) -> None:
        """
        Render the pheromone on the given surface.

        The pheromone is drawn as a blue circle with intensity
        proportional to its strength.

        Args:
            surface: Pygame surface to draw on
        """
        # Calculate blue intensity based on strength
        intensity = int(
            (self.strength / CONFIG.pheromone.INITIAL_STRENGTH) * 255
        )

        pygame.draw.circle(
            surface,
            (0, 0, intensity),
            (self.x, self.y),
            CONFIG.pheromone.RADIUS
        )

    def __hash__(self) -> int:
        """
        Make Pheromone hashable for use in sets.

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
