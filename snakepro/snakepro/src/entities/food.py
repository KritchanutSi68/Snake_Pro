"""
entities/food.py
─────────────────────────────────────────────────────────────
OOP  — Inheritance + Polymorphism
       NormalFood and GoldenFood both extend AbstractFood.
       The Template Method in AbstractFood.draw() calls their
       overridden _get_sprite / _get_glow_color polymorphically.
"""
from __future__ import annotations
import pygame
from config.settings import FOOD_SCORE, GOLDEN_SCORE, GOLDEN_LIFETIME
from src.entities.base import AbstractFood


class NormalFood(AbstractFood):
    """Standard red apple — 10 points."""

    _cache: dict[int, pygame.Surface] = {}

    @property
    def score_value(self) -> int:
        return FOOD_SCORE

    @property
    def is_expired(self) -> bool:
        return False   # normal food never expires

    def _get_sprite(self, size: int) -> pygame.Surface:
        if size not in NormalFood._cache:
            from src.core.asset_manager import AssetManager
            NormalFood._cache[size] = pygame.transform.smoothscale(
                AssetManager.instance().apple, (size, size)
            )
        return NormalFood._cache[size]

    def _get_glow_color(self) -> tuple[int, int, int]:
        return (255, 60, 60)


class GoldenFood(AbstractFood):
    """Golden apple — 50 points, disappears after GOLDEN_LIFETIME ticks."""

    _cache: dict[int, pygame.Surface] = {}

    @property
    def score_value(self) -> int:
        return GOLDEN_SCORE

    @property
    def is_expired(self) -> bool:
        return self._tick >= GOLDEN_LIFETIME

    def _get_sprite(self, size: int) -> pygame.Surface:
        if size not in GoldenFood._cache:
            from src.core.asset_manager import AssetManager
            GoldenFood._cache[size] = pygame.transform.smoothscale(
                AssetManager.instance().golden_apple, (size, size)
            )
        return GoldenFood._cache[size]

    def _get_glow_color(self) -> tuple[int, int, int]:
        return (255, 210, 30)

    def draw(self, surface: pygame.Surface) -> None:
        """Override: add countdown ring when near expiry."""
        super().draw(surface)
        remaining = GOLDEN_LIFETIME - self._tick
        if remaining < 90:
            self._draw_countdown(surface, remaining)

    def _draw_countdown(self, surface: pygame.Surface, remaining: int) -> None:
        import math
        from config.settings import CELL_SIZE
        gx, gy = self._pos
        cx = gx * CELL_SIZE + CELL_SIZE // 2
        cy = gy * CELL_SIZE + CELL_SIZE // 2
        angle = 360 * remaining / 90
        alpha = int(255 * remaining / 90)
        r = CELL_SIZE // 2 + 6
        rect = pygame.Rect(cx - r, cy - r, r * 2, r * 2)
        # Draw arc approximation using many small lines
        steps = max(8, int(angle / 5))
        for i in range(steps):
            a0 = math.radians(-90 + angle * i / steps)
            a1 = math.radians(-90 + angle * (i + 1) / steps)
            x0 = cx + int(r * math.cos(a0))
            y0 = cy + int(r * math.sin(a0))
            x1 = cx + int(r * math.cos(a1))
            y1 = cy + int(r * math.sin(a1))
            pygame.draw.line(surface, (255, 220, 60, alpha), (x0, y0), (x1, y1), 2)
