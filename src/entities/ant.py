"""
Ant entity for the ant simulation.

This module defines the Ant class representing individual ants in the colony
with behaviors including food foraging, pheromone following, and navigation.
"""

import math
import random
from typing import Optional, TYPE_CHECKING, Tuple

import pygame

from src.config import CONFIG
from src.core.utils import squared_distance, calculate_direction

if TYPE_CHECKING:
    from src.entities.food import Food
    from src.core.spatial_manager import SpatialManager


class Ant:
    """
    Represents an individual ant in the colony.

    Ants exhibit emergent swarm behavior through simple local rules:
    1. Search for food randomly or by following pheromone trails
    2. Collect food when found
    3. Return to the anthill while leaving pheromone trails
    4. Drop food at the anthill and repeat

    Attributes:
        x: Current X coordinate
        y: Current Y coordinate
        direction: Current movement direction in radians
        speed: Movement speed in pixels per frame
        has_food: Whether the ant is currently carrying food
        food_target: Food object the ant is targeting (if any)
        food_amount: Amount of food currently carried
        direction_change_cooldown: Frames until next direction change allowed
        pheromone_cooldown: Frames until next pheromone drop
    """

    def __init__(self, x: float, y: float) -> None:
        """
        Initialize an ant at the given position.

        Args:
            x: Starting X coordinate (typically anthill position)
            y: Starting Y coordinate (typically anthill position)
        """
        self.x = x
        self.y = y
        self.speed = CONFIG.ant.SPEED
        self.direction = random.uniform(0, 2 * math.pi)
        self.has_food = False
        self.food_target: Optional['Food'] = None
        self.food_amount = 0
        self.direction_change_cooldown = 0
        self.pheromone_cooldown = CONFIG.ant.PHEROMONE_DROP_COOLDOWN

    def update(
        self,
        food_manager: 'SpatialManager',
        pheromone_manager: 'SpatialManager',
        anthill_pos: Tuple[int, int]
    ) -> None:
        """
        Update ant state and position for one frame.

        Args:
            food_manager: Spatial manager containing food objects
            pheromone_manager: Spatial manager containing pheromones
            anthill_pos: Position of the anthill (x, y)
        """
        self._check_anthill_arrival(anthill_pos)
        self._update_behavior(food_manager, pheromone_manager, anthill_pos)
        self._apply_random_wandering()
        self._drop_pheromone_if_carrying_food(pheromone_manager)
        self._move()
        self._handle_boundary_collision()
        self._update_cooldowns()

    def _check_anthill_arrival(self, anthill_pos: Tuple[int, int]) -> None:
        """
        Check if ant has reached the anthill and drop food if carrying.

        Args:
            anthill_pos: Position of the anthill (x, y)
        """
        if squared_distance((self.x, self.y), anthill_pos) < (self.speed * 2) ** 2:
            self.has_food = False
            self.food_target = None
            self.food_amount = 0
            self.direction_change_cooldown = 0

    def _update_behavior(
        self,
        food_manager: 'SpatialManager',
        pheromone_manager: 'SpatialManager',
        anthill_pos: Tuple[int, int]
    ) -> None:
        """
        Update ant behavior based on current state.

        Args:
            food_manager: Spatial manager containing food objects
            pheromone_manager: Spatial manager containing pheromones
            anthill_pos: Position of the anthill (x, y)
        """
        if self.direction_change_cooldown > 0:
            return

        # Priority 1: Look for food if not carrying any
        if not self.food_target:
            self._search_for_food(food_manager)

        # Priority 2: Move toward and collect food if targeted
        if not self.has_food and self.food_target:
            self._approach_and_collect_food(food_manager)

        # Priority 3: Return to anthill if carrying food
        if not self.food_target and self.has_food:
            self._return_to_anthill(anthill_pos)

        # Priority 4: Follow pheromone trails if searching
        if not self.food_target and not self.has_food:
            self._follow_pheromones(pheromone_manager, anthill_pos)

        self.direction_change_cooldown = CONFIG.ant.DIRECTION_CHANGE_COOLDOWN

    def _search_for_food(self, food_manager: 'SpatialManager') -> None:
        """
        Search for nearby food sources.

        Args:
            food_manager: Spatial manager containing food objects
        """
        for tile_set, _ in food_manager.query_radius(
            self.x, self.y, CONFIG.ant.FOOD_DETECTION_RANGE_SQ
        ):
            for food in tile_set:
                distance = squared_distance((self.x, self.y), (food.x, food.y))
                if (
                    self.food_amount < CONFIG.ant.MAX_FOOD_CAPACITY
                    and not self.has_food
                    and distance < CONFIG.ant.FOOD_DETECTION_RANGE_SQ
                ):
                    self.direction = calculate_direction(
                        self.x, self.y, food.x, food.y
                    )
                    self.food_target = food
                    return

    def _approach_and_collect_food(self, food_manager: 'SpatialManager') -> None:
        """
        Move toward targeted food and collect it when close enough.

        Args:
            food_manager: Spatial manager containing food objects
        """
        if not self.food_target:
            return

        distance = squared_distance(
            (self.x, self.y),
            (self.food_target.x, self.food_target.y)
        )

        # Update direction toward food
        self.direction = calculate_direction(
            self.x, self.y, self.food_target.x, self.food_target.y
        )

        # Collect food if close enough
        if distance < CONFIG.ant.FOOD_COLLECTION_RANGE_SQ:
            if food_manager.remove(self.food_target):
                self.food_amount += 1
                if self.food_amount >= CONFIG.ant.MAX_FOOD_CAPACITY:
                    self.has_food = True
            self.food_target = None

    def _return_to_anthill(self, anthill_pos: Tuple[int, int]) -> None:
        """
        Navigate back to the anthill with food.

        Args:
            anthill_pos: Position of the anthill (x, y)
        """
        self.direction = calculate_direction(
            self.x, self.y, anthill_pos[0], anthill_pos[1]
        ) + random.uniform(-0.5, 0.5)

    def _follow_pheromones(
        self,
        pheromone_manager: 'SpatialManager',
        anthill_pos: Tuple[int, int]
    ) -> None:
        """
        Follow pheromone trails leading away from the anthill.

        Args:
            pheromone_manager: Spatial manager containing pheromones
            anthill_pos: Position of the anthill (x, y)
        """
        for tile_set, _ in pheromone_manager.query_radius(
            self.x, self.y, CONFIG.ant.PHEROMONE_DETECTION_RANGE_SQ
        ):
            for pheromone in tile_set:
                distance = squared_distance(
                    (self.x, self.y),
                    (pheromone.x, pheromone.y)
                )

                if distance < CONFIG.ant.PHEROMONE_DETECTION_RANGE_SQ:
                    # Calculate direction to pheromone and to anthill
                    direction_to_pheromone = calculate_direction(
                        self.x, self.y, pheromone.x, pheromone.y
                    )
                    direction_to_anthill = calculate_direction(
                        self.x, self.y, anthill_pos[0], anthill_pos[1]
                    )

                    # Only follow if pheromone is away from anthill
                    if abs(direction_to_pheromone - direction_to_anthill) > (
                        math.pi * CONFIG.ant.PHEROMONE_DIRECTION_THRESHOLD
                    ):
                        self.direction = direction_to_pheromone
                        return

    def _apply_random_wandering(self) -> None:
        """Add random variance to direction for natural movement."""
        self.direction += random.uniform(
            -CONFIG.ant.DIRECTION_RANDOM_VARIANCE,
            CONFIG.ant.DIRECTION_RANDOM_VARIANCE
        )

    def _drop_pheromone_if_carrying_food(
        self,
        pheromone_manager: 'SpatialManager'
    ) -> None:
        """
        Drop pheromone trails when carrying food.

        Args:
            pheromone_manager: Spatial manager to add pheromones to
        """
        if not self.has_food:
            return

        if self.pheromone_cooldown == 0:
            pheromone_manager.add(int(self.x), int(self.y))
            self.pheromone_cooldown = CONFIG.ant.PHEROMONE_DROP_COOLDOWN
        else:
            self.pheromone_cooldown -= 1

    def _move(self) -> None:
        """Update position based on current direction and speed."""
        self.x += self.speed * math.cos(self.direction)
        self.y += self.speed * math.sin(self.direction)

    def _handle_boundary_collision(self) -> None:
        """Reverse direction when hitting screen boundaries."""
        if (
            self.x > CONFIG.display.WIDTH
            or self.x < 0
            or self.y > CONFIG.display.HEIGHT
            or self.y < 0
        ):
            self.direction -= math.pi

    def _update_cooldowns(self) -> None:
        """Decrement cooldown timers."""
        if self.direction_change_cooldown > 0:
            self.direction_change_cooldown -= 1

    def draw(self, surface: pygame.Surface) -> None:
        """
        Render the ant on the given surface.

        Ants are drawn as green circles when carrying food,
        white circles otherwise.

        Args:
            surface: Pygame surface to draw on
        """
        color = (
            CONFIG.colors.GREEN.as_tuple()
            if self.has_food
            else CONFIG.colors.WHITE.as_tuple()
        )
        pygame.draw.circle(
            surface,
            color,
            (int(self.x), int(self.y)),
            CONFIG.ant.RADIUS
        )
