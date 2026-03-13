"""
systems/food_system.py
─────────────────────────────────────────────────────────────
SRP  — all food-lifecycle logic here (spawn, update, expire)
OCP  — new food types need no changes here; factory handles it
Composition — FoodSystem owns an AbstractFood (not a concrete type)
Observer  — publishes FOOD_EATEN / GOLDEN_EATEN / GOLDEN_SPAWNED
"""
from __future__ import annotations
import random
import pygame
from config.settings import COLS, ROWS
from src.entities.base import AbstractFood
from src.entities.food import NormalFood
from src.patterns.factory import FoodFactory
from src.patterns.observer import EventBus, GameEvent


class FoodSystem:
    """
    Manages the single active food item.
    Decides when to spawn a golden apple and when it expires.
    """

    def __init__(self) -> None:
        self._food: AbstractFood = NormalFood((0, 0))
        self._is_golden = False

    # ── Spawn ─────────────────────────────────────────────────────────
    def spawn(self, occupied: set[tuple[int,int]]) -> None:
        all_cells = {(x, y) for x in range(COLS) for y in range(ROWS)}
        free = list(all_cells - occupied)
        if not free:
            return
        pos           = random.choice(free)
        self._food    = FoodFactory.create(pos)
        self._is_golden = not isinstance(self._food, NormalFood)
        if self._is_golden:
            EventBus().publish(GameEvent.GOLDEN_SPAWNED)

    # ── Update (called each game tick) ────────────────────────────────
    def update(self, occupied: set[tuple[int,int]]) -> None:
        self._food.update()
        if self._food.is_expired:
            EventBus().publish(GameEvent.GOLDEN_EXPIRED)
            # Force normal food after golden expires
            from src.entities.food import NormalFood as NF
            all_cells = {(x, y) for x in range(COLS) for y in range(ROWS)}
            free = list(all_cells - occupied)
            pos  = random.choice(free) if free else (1, 1)
            self._food    = NF(pos)
            self._is_golden = False

    # ── Check eat ─────────────────────────────────────────────────────
    def check_eaten(self, head: tuple[int,int],
                    occupied: set[tuple[int,int]]) -> int:
        """Returns score gained (0 if not eaten)."""
        if head != self._food.position:
            return 0
        gained = self._food.score_value
        event  = (GameEvent.GOLDEN_EATEN if self._is_golden
                  else GameEvent.FOOD_EATEN)
        EventBus().publish(event, gained)
        self.spawn(occupied)
        return gained

    # ── Draw ──────────────────────────────────────────────────────────
    def draw(self, surface: pygame.Surface) -> None:
        self._food.draw(surface)

    @property
    def position(self) -> tuple[int,int]:
        return self._food.position
