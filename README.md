# Ant Colony Simulation

A Python simulation of ant colony foraging behavior using emergent swarm intelligence and pheromone trail following.

## Features

- **Emergent Behavior**: Complex colony patterns emerge from simple individual ant rules
- **Pheromone Trails**: Ants leave chemical trails that guide others to food sources (stigmergy)
- **Spatial Optimization**: Grid-based spatial partitioning for efficient collision detection (O(n) instead of O(n²))
- **Interactive**: Click to spawn food clusters and watch the colony adapt
- **Real-time Visualization**: See ants, food, and pheromone trails in action

## How It Works

### Ant Behavior Rules

Each ant follows simple local rules that create complex emergent behavior:

1. **Searching**: When not carrying food, ants wander randomly or follow pheromone trails
2. **Food Detection**: Ants can detect food within a certain radius
3. **Collection**: When close enough to food, ants collect it
4. **Returning**: Ants carrying food navigate back to the anthill while dropping pheromone trails
5. **Trail Following**: Other ants follow these trails, creating efficient pathways to food

### Technical Features

- **Clean Code Architecture**: Modular design following SOLID principles
- **Type Safety**: Full type hints throughout the codebase
- **PEP 8 Compliant**: Follows Python style guidelines
- **Documented**: Comprehensive docstrings for all classes and methods
- **Optimized**: Spatial partitioning reduces computational complexity

## Project Structure

```
ant_simulation_0.1/
├── main.py                 # Entry point
├── src/
│   ├── config.py          # Configuration using dataclasses
│   ├── simulation.py      # Main simulation controller
│   ├── renderer.py        # Rendering logic
│   ├── entities/          # Game entities
│   │   ├── ant.py        # Ant class with behavior logic
│   │   ├── food.py       # Food particle class
│   │   └── pheromone.py  # Pheromone trail class
│   └── core/             # Core utilities
│       ├── spatial_manager.py  # Grid-based spatial partitioning
│       └── utils.py             # Helper functions
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd ant_simulation_0.1
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the simulation:
```bash
python main.py
```

### Controls

- **Left Click**: Spawn food cluster at mouse position
- **Close Window**: Exit simulation

## Configuration

All simulation parameters can be modified in `src/config.py`:

- **Display Settings**: Window size, FPS
- **Ant Behavior**: Speed, detection ranges, pheromone behavior
- **Spatial Partitioning**: Grid resolution for optimization
- **Visual Settings**: Colors, sizes

Example:
```python
@dataclass(frozen=True)
class AntConfig:
    COUNT: int = 100              # Number of ants
    SPEED: int = 1                # Movement speed
    FOOD_DETECTION_RANGE_SQ: int = 100 ** 2  # Detection radius
```

## Code Quality

This project demonstrates clean code principles:

- **Single Responsibility**: Each class has one clear purpose
- **DRY (Don't Repeat Yourself)**: Utility functions eliminate duplication
- **Type Safety**: Type hints throughout for better IDE support and error prevention
- **Documentation**: Docstrings for all public methods and classes
- **Separation of Concerns**: Logic, rendering, and configuration are separated
- **Modularity**: Easy to extend with new behaviors or entities

## Performance

The simulation uses **spatial partitioning** to optimize object queries:

- Grid divides the screen into tiles
- Objects are stored in tile-based sets
- BFS algorithm finds nearby objects efficiently
- Reduces complexity from O(n²) to approximately O(n)

With 100 ants, the simulation runs smoothly at 60 FPS.

## Original vs Refactored

**Before**:
- Single 295-line file
- No type hints
- Mixed camelCase and snake_case
- No documentation
- Global variables throughout

**After**:
- Modular structure with 10+ files
- Full type safety
- PEP 8 compliant
- Comprehensive documentation
- Object-oriented architecture

## License

This project is provided as-is for educational purposes.

## Contributing

This is an educational project demonstrating clean code practices. Feel free to fork and experiment!

## Future Enhancements

Potential improvements:
- Add queen ant and reproduction
- Implement multiple colonies
- Add obstacles and pathfinding
- Statistics dashboard (food collected, efficiency metrics)
- Save/load simulation states
- Configurable UI for real-time parameter adjustment
