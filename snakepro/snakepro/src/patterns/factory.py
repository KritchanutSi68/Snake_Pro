"""
patterns/factory.py
─────────────────────────────────────────────────────────────
Design Pattern: Factory Method  (Creational)

FoodFactory decides whether to create a NormalFood or GoldenFood.
ObstacleFactory creates the right Obstacle subclass by kind string.

SOLID alignment:
  • OCP  — add new food/obstacle types without changing callers
  • SRP  — creation logic isolated here, not scattered in game loop
  • DIP  — callers depend on abstract base types
"""
from __future__ import annotations
import random
from config.settings import GOLDEN_PROBABILITY, OBS_ROCK, OBS_BUSH, OBS_LOG


class FoodFactory:
    """Creates either NormalFood or GoldenFood."""

    @staticmethod
    def create(pos: tuple[int, int]) -> "AbstractFood":          # type: ignore[name-defined]
        # Import here to avoid circular deps
        from src.entities.food import NormalFood, GoldenFood
        if random.random() < GOLDEN_PROBABILITY:
            return GoldenFood(pos)
        return NormalFood(pos)


class ObstacleFactory:
    """Creates obstacle entities by kind string."""

    _registry: dict[str, type] = {}

    @classmethod
    def register(cls, kind: str, klass: type) -> None:
        cls._registry[kind] = klass

    @classmethod
    def create(cls, kind: str, pos: tuple[int, int]) -> "AbstractObstacle":   # type: ignore
        from src.entities.obstacle import RockObstacle, BushObstacle, LogObstacle
        # Lazy-register on first call
        if not cls._registry:
            cls._registry = {
                OBS_ROCK: RockObstacle,
                OBS_BUSH: BushObstacle,
                OBS_LOG:  LogObstacle,
            }
        klass = cls._registry.get(kind)
        if klass is None:
            raise ValueError(f"Unknown obstacle kind: {kind!r}")
        return klass(pos)
