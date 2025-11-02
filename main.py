"""
Ant Colony Simulation - Entry Point

This is the main entry point for the ant colony simulation.
Run this file to start the simulation.

Usage:
    python main.py
"""

from src.simulation import AntSimulation


def main() -> None:
    """Initialize and run the ant colony simulation."""
    simulation = AntSimulation()
    simulation.run()


if __name__ == "__main__":
    main()
