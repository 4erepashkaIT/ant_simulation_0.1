"""
Rendering module for the ant simulation.

This module handles all drawing operations for the simulation,
separating rendering concerns from game logic.
"""

from typing import List, Tuple

import pygame

from src.config import CONFIG
from src.entities.ant import Ant
from src.core.spatial_manager import SpatialManager


class SimulationRenderer:
    """
    Handles rendering of all simulation elements.

    This class is responsible for drawing the screen, including
    the anthill, ants, food, pheromones, and optional debug visuals.
    """

    def __init__(self, screen: pygame.Surface) -> None:
        """
        Initialize the renderer.

        Args:
            screen: Pygame surface to render to
        """
        self.screen = screen
        self._anthill_pos = CONFIG.anthill.get_position(
            CONFIG.display.WIDTH,
            CONFIG.display.HEIGHT
        )

    def render_frame(
        self,
        ants: List[Ant],
        food_manager: SpatialManager,
        pheromone_manager: SpatialManager
    ) -> None:
        """
        Render a complete frame of the simulation.

        Args:
            ants: List of all ants in the simulation
            food_manager: Spatial manager containing food
            pheromone_manager: Spatial manager containing pheromones
        """
        self._clear_screen()
        self._render_pheromones(pheromone_manager)
        self._render_anthill()
        self._render_ants(ants)
        self._render_food(food_manager)
        pygame.display.flip()

    def _clear_screen(self) -> None:
        """Fill the screen with background color."""
        self.screen.fill(CONFIG.colors.BLACK.as_tuple())

    def _render_anthill(self) -> None:
        """Draw the anthill at the center of the screen."""
        pygame.draw.circle(
            self.screen,
            CONFIG.colors.YELLOW.as_tuple(),
            self._anthill_pos,
            CONFIG.anthill.RADIUS
        )

    def _render_ants(self, ants: List[Ant]) -> None:
        """
        Draw all ants.

        Args:
            ants: List of ants to render
        """
        for ant in ants:
            ant.draw(self.screen)

    def _render_food(self, food_manager: SpatialManager) -> None:
        """
        Draw all food particles.

        Args:
            food_manager: Spatial manager containing food
        """
        for row in food_manager.repository:
            for tile in row:
                for food in tile:
                    food.draw(self.screen)

    def _render_pheromones(self, pheromone_manager: SpatialManager) -> None:
        """
        Draw all pheromones.

        Args:
            pheromone_manager: Spatial manager containing pheromones
        """
        for row in pheromone_manager.repository:
            for tile in row:
                for pheromone in tile:
                    pheromone.draw(self.screen)

    def render_debug_grid(self) -> None:
        """
        Render the spatial partitioning grid for debugging.

        This shows the tile boundaries used for spatial optimization.
        """
        tile_width, tile_height = CONFIG.spatial.get_tile_size(
            CONFIG.display.WIDTH,
            CONFIG.display.HEIGHT
        )

        for row in range(CONFIG.spatial.ROWS):
            for col in range(CONFIG.spatial.COLS):
                pygame.draw.rect(
                    self.screen,
                    CONFIG.colors.GRAY.as_tuple(),
                    (
                        col * tile_width,
                        row * tile_height,
                        tile_width,
                        tile_height
                    ),
                    width=1
                )

    def render_debug_ant_radius(self, ants: List[Ant]) -> None:
        """
        Render detection radius circles around ants for debugging.

        Args:
            ants: List of ants to show detection radius for
        """
        import math
        for ant in ants:
            pygame.draw.circle(
                self.screen,
                CONFIG.colors.WHITE.as_tuple(),
                (int(ant.x), int(ant.y)),
                radius=int(math.sqrt(CONFIG.ant.FOOD_DETECTION_RANGE_SQ)),
                width=1
            )
