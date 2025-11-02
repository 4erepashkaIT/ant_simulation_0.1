"""
Spatial partitioning manager for efficient object queries.

This module implements a grid-based spatial partitioning system to optimize
collision detection and proximity queries from O(n²) to approximately O(n).
"""

from collections import deque
from typing import Any, Callable, List, Set, Tuple, TypeVar

from src.config import CONFIG

T = TypeVar('T')


class SpatialManager:
    """
    Manages objects using a grid-based spatial partitioning system.

    This class divides the screen into a grid of tiles and stores objects
    in sets based on their position. This allows for efficient spatial queries
    using a BFS approach to find all objects within a certain radius.

    Attributes:
        _repository: 2D list of sets containing objects in each tile
        _object_factory: Factory function to create new objects
        _tile_width: Width of each tile in pixels
        _tile_height: Height of each tile in pixels
    """

    def __init__(self, object_factory: Callable[[int, int], T]) -> None:
        """
        Initialize the spatial manager.

        Args:
            object_factory: Callable that creates objects given (x, y) coordinates
        """
        self._repository: List[List[Set[T]]] = [
            [set() for _ in range(CONFIG.spatial.COLS)]
            for _ in range(CONFIG.spatial.ROWS)
        ]
        self._object_factory = object_factory
        self._tile_width = CONFIG.display.WIDTH // CONFIG.spatial.COLS
        self._tile_height = CONFIG.display.HEIGHT // CONFIG.spatial.ROWS

    def _check_tile_overlap(
        self, radius_squared: float, center_x: float, center_y: float,
        row: int, col: int
    ) -> bool:
        """
        Check if a circle overlaps with a rectangular tile.

        This uses the algorithm from:
        https://www.geeksforgeeks.org/check-if-any-point-overlaps-the-given-circle-and-rectangle/

        Args:
            radius_squared: Squared radius of the circle
            center_x: X coordinate of circle center
            center_y: Y coordinate of circle center
            row: Row index of the tile
            col: Column index of the tile

        Returns:
            True if the circle overlaps with the tile, False otherwise
        """
        # Calculate tile boundaries
        tile_x1 = col * self._tile_width
        tile_y1 = row * self._tile_height
        tile_x2 = (col + 1) * self._tile_width
        tile_y2 = (row + 1) * self._tile_height

        # Find the nearest point on the rectangle to the center of the circle
        nearest_x = max(tile_x1, min(center_x, tile_x2))
        nearest_y = max(tile_y1, min(center_y, tile_y2))

        # Calculate squared distance from circle center to nearest point
        distance_x = nearest_x - center_x
        distance_y = nearest_y - center_y

        return (distance_x ** 2 + distance_y ** 2) <= radius_squared

    def query_radius(
        self, x: float, y: float, radius_squared: float
    ) -> List[Tuple[Set[T], Tuple[int, int]]]:
        """
        Find all objects within a given radius using BFS.

        This method uses breadth-first search to efficiently find all tiles
        that overlap with the query circle, then returns the objects in those tiles.

        Args:
            x: X coordinate of the query center
            y: Y coordinate of the query center
            radius_squared: Squared radius of the query circle

        Returns:
            List of tuples containing (set of objects, (row, col) of tile)
        """
        # Calculate starting tile, ensuring it's within bounds
        row = min(int(y // self._tile_height), CONFIG.spatial.ROWS - 1)
        col = min(int(x // self._tile_width), CONFIG.spatial.COLS - 1)

        # BFS setup
        queue: deque[Tuple[int, int]] = deque([(row, col)])
        visited: Set[Tuple[int, int]] = {(row, col)}
        result: List[Tuple[Set[T], Tuple[int, int]]] = []

        # Adjacent tile directions (up, left, down, right)
        directions = ((-1, 0), (0, -1), (1, 0), (0, 1))

        while queue:
            current_row, current_col = queue.popleft()

            # Check if this tile overlaps with the query circle
            if self._check_tile_overlap(radius_squared, x, y, current_row, current_col):
                result.append((
                    self._repository[current_row][current_col],
                    (current_row, current_col)
                ))

                # Add adjacent tiles to the queue
                for direction_row, direction_col in directions:
                    new_row = current_row + direction_row
                    new_col = current_col + direction_col
                    new_tile = (new_row, new_col)

                    # Check if tile is valid and not yet visited
                    if (
                        new_tile not in visited
                        and 0 <= new_row < CONFIG.spatial.ROWS
                        and 0 <= new_col < CONFIG.spatial.COLS
                        and self._repository[new_row][new_col]  # Only if tile has objects
                    ):
                        queue.append(new_tile)
                        visited.add(new_tile)

        return result

    def add(self, x: float, y: float) -> None:
        """
        Add a new object at the specified position.

        Args:
            x: X coordinate for the new object
            y: Y coordinate for the new object
        """
        row = int(y // self._tile_height)
        col = int(x // self._tile_width)

        # Ensure position is within bounds
        if 0 <= row < CONFIG.spatial.ROWS and 0 <= col < CONFIG.spatial.COLS:
            new_object = self._object_factory(int(x), int(y))
            self._repository[row][col].add(new_object)

    def remove(self, obj: T) -> bool:
        """
        Remove an object from the spatial manager.

        Args:
            obj: Object to remove (must have x and y attributes)

        Returns:
            True if the object was found and removed, False otherwise
        """
        row = int(obj.y // self._tile_height)
        col = int(obj.x // self._tile_width)

        # Ensure position is within bounds
        if 0 <= row < CONFIG.spatial.ROWS and 0 <= col < CONFIG.spatial.COLS:
            if obj in self._repository[row][col]:
                self._repository[row][col].remove(obj)
                return True

        return False

    def get_all_objects(self) -> List[Tuple[Set[T], Tuple[int, int]]]:
        """
        Get all objects in the spatial manager.

        Returns:
            List of tuples containing (set of objects, (row, col) of tile)
        """
        result = []
        for row_idx in range(CONFIG.spatial.ROWS):
            for col_idx in range(CONFIG.spatial.COLS):
                if self._repository[row_idx][col_idx]:
                    result.append((
                        self._repository[row_idx][col_idx],
                        (row_idx, col_idx)
                    ))
        return result

    @property
    def repository(self) -> List[List[Set[T]]]:
        """
        Get direct access to the repository for iteration.

        Returns:
            2D list of sets containing all objects
        """
        return self._repository
