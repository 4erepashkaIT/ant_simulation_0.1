"""
Main simulation controller for the ant colony simulation.

This module contains the AntSimulation class that orchestrates all
aspects of the simulation including game loop, event handling, and
entity management.
"""

import random
from typing import List

import pygame

from src.config import CONFIG
from src.entities.ant import Ant
from src.entities.food import Food
from src.entities.pheromone import Pheromone
from src.core.spatial_manager import SpatialManager
from src.renderer import SimulationRenderer


class AntSimulation:
    """
    Main controller for the ant colony simulation.

    This class manages the simulation lifecycle including initialization,
    game loop, event handling, and coordination between all components.

    Attributes:
        screen: Pygame display surface
        clock: Pygame clock for FPS control
        food_manager: Spatial manager for food objects
        pheromone_manager: Spatial manager for pheromone objects
        ants: List of all ants in the simulation
        renderer: Handles all rendering operations
        running: Whether the simulation is currently running
    """

    def __init__(self) -> None:
        """Initialize the simulation and all its components."""
        pygame.init()

        # Display setup
        self.screen = pygame.display.set_mode((
            CONFIG.display.WIDTH,
            CONFIG.display.HEIGHT
        ))
        pygame.display.set_caption(CONFIG.display.WINDOW_TITLE)

        # Game clock
        self.clock = pygame.time.Clock()

        # Spatial managers
        self.food_manager = SpatialManager(Food)
        self.pheromone_manager = SpatialManager(Pheromone)

        # Create ants at the anthill
        anthill_pos = CONFIG.anthill.get_position(
            CONFIG.display.WIDTH,
            CONFIG.display.HEIGHT
        )
        self.ants: List[Ant] = [
            Ant(anthill_pos[0], anthill_pos[1])
            for _ in range(CONFIG.ant.COUNT)
        ]

        # Renderer
        self.renderer = SimulationRenderer(self.screen)

        # Simulation state
        self.running = False

        # Spawn initial food
        self._spawn_initial_food()

    def _spawn_initial_food(self) -> None:
        """Spawn initial food clusters for the simulation."""
        # Top cluster
        self._spawn_food_cluster(480, 150, CONFIG.food.SPAWN_AMOUNT_PER_CLICK * 3)
        # Bottom cluster
        self._spawn_food_cluster(480, 930, CONFIG.food.SPAWN_AMOUNT_PER_CLICK * 3)

    def _spawn_food_cluster(self, x: int, y: int, amount: int) -> None:
        """
        Spawn a cluster of food at a given position.

        Args:
            x: Center X coordinate of the cluster
            y: Center Y coordinate of the cluster
            amount: Number of food particles to spawn
        """
        for _ in range(amount):
            food_x = random.uniform(
                x - CONFIG.food.SPAWN_RANGE,
                x + CONFIG.food.SPAWN_RANGE
            )
            food_y = random.uniform(
                y - CONFIG.food.SPAWN_RANGE,
                y + CONFIG.food.SPAWN_RANGE
            )
            self.food_manager.add(int(food_x), int(food_y))

    def _handle_events(self) -> None:
        """Process pygame events including quit and mouse clicks."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                self._spawn_food_cluster(
                    mouse_x,
                    mouse_y,
                    CONFIG.food.SPAWN_AMOUNT_PER_CLICK
                )

    def _update_pheromones(self) -> None:
        """Update all pheromones and remove expired ones."""
        # Collect expired pheromones to avoid modifying set during iteration
        expired_pheromones = []

        for row in self.pheromone_manager.repository:
            for tile in row:
                for pheromone in tile:
                    pheromone.decay()
                    if pheromone.is_expired():
                        expired_pheromones.append(pheromone)

        # Remove expired pheromones
        for pheromone in expired_pheromones:
            self.pheromone_manager.remove(pheromone)

    def _update_ants(self) -> None:
        """Update all ants' states and positions."""
        anthill_pos = CONFIG.anthill.get_position(
            CONFIG.display.WIDTH,
            CONFIG.display.HEIGHT
        )

        for ant in self.ants:
            ant.update(
                self.food_manager,
                self.pheromone_manager,
                anthill_pos
            )

    def _update(self) -> None:
        """Update all simulation entities for one frame."""
        self._update_pheromones()
        self._update_ants()

    def _render(self) -> None:
        """Render all simulation elements."""
        self.renderer.render_frame(
            self.ants,
            self.food_manager,
            self.pheromone_manager
        )

    def run(self) -> None:
        """
        Run the main simulation loop.

        This method starts the simulation and runs until the user closes
        the window. Each iteration processes events, updates entities,
        and renders the frame.
        """
        self.running = True

        while self.running:
            self._handle_events()
            self._update()
            self._render()
            self.clock.tick(CONFIG.display.FPS)

        pygame.quit()
