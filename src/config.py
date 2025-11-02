"""
Configuration module for ant simulation.

This module contains all configuration parameters and constants used throughout
the ant colony simulation, organized using dataclasses for better type safety
and maintainability.
"""

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Color:
    """RGB color representation."""

    r: int
    g: int
    b: int

    def as_tuple(self) -> Tuple[int, int, int]:
        """Return color as tuple for pygame."""
        return (self.r, self.g, self.b)


@dataclass(frozen=True)
class Colors:
    """Color palette for the simulation."""

    BLACK: Color = Color(0, 0, 0)
    WHITE: Color = Color(255, 255, 255)
    GREEN: Color = Color(0, 255, 0)
    RED: Color = Color(255, 0, 0)
    BLUE: Color = Color(0, 0, 255)
    YELLOW: Color = Color(255, 255, 0)
    GRAY: Color = Color(128, 128, 128)


@dataclass(frozen=True)
class DisplayConfig:
    """Display and rendering configuration."""

    WIDTH: int = 960
    HEIGHT: int = 1080
    FPS: int = 60
    WINDOW_TITLE: str = "Ant Colony Simulation"


@dataclass(frozen=True)
class SpatialConfig:
    """Spatial partitioning configuration for performance optimization."""

    COLS: int = 32
    ROWS: int = 18

    def get_tile_size(self, width: int, height: int) -> Tuple[int, int]:
        """Calculate tile dimensions based on screen size."""
        return width // self.COLS, height // self.ROWS


@dataclass(frozen=True)
class AntConfig:
    """Ant behavior configuration."""

    COUNT: int = 100
    SPEED: int = 1
    MAX_FOOD_CAPACITY: int = 1
    DIRECTION_CHANGE_COOLDOWN: int = 5
    DIRECTION_RANDOM_VARIANCE: float = 0.2
    RADIUS: int = 3

    # Detection ranges (squared for performance)
    FOOD_DETECTION_RANGE_SQ: int = 100 ** 2
    FOOD_COLLECTION_RANGE_SQ: int = 10 ** 2
    PHEROMONE_DETECTION_RANGE_SQ: int = 200 ** 2

    # Pheromone behavior
    PHEROMONE_DROP_COOLDOWN: int = 30
    PHEROMONE_DIRECTION_THRESHOLD: float = 0.7  # For pheromone following


@dataclass(frozen=True)
class PheromoneConfig:
    """Pheromone trail configuration."""

    INITIAL_STRENGTH: int = 100
    DECAY_RATE: int = 1
    RADIUS: int = 3


@dataclass(frozen=True)
class FoodConfig:
    """Food source configuration."""

    SPAWN_RANGE: int = 50
    SPAWN_AMOUNT_PER_CLICK: int = 40
    RADIUS: int = 1


@dataclass(frozen=True)
class AnthillConfig:
    """Anthill configuration."""

    RADIUS: int = 20

    def get_position(self, width: int, height: int) -> Tuple[int, int]:
        """Calculate anthill position (center of screen)."""
        return width // 2, height // 2


@dataclass(frozen=True)
class SimulationConfig:
    """Main configuration container for the entire simulation."""

    display: DisplayConfig = DisplayConfig()
    spatial: SpatialConfig = SpatialConfig()
    ant: AntConfig = AntConfig()
    pheromone: PheromoneConfig = PheromoneConfig()
    food: FoodConfig = FoodConfig()
    anthill: AnthillConfig = AnthillConfig()
    colors: Colors = Colors()


# Global configuration instance
CONFIG = SimulationConfig()
