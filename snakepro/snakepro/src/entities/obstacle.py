"""
entities/obstacle.py
─────────────────────────────────────────────────────────────
OOP  — Inheritance + Polymorphism
       Three obstacle types differ only in passability and sprite.
LSP  — all are substitutable for AbstractObstacle
OCP  — new obstacle types added by subclassing, not editing
"""
from __future__ import annotations
import pygame
from config.settings import CELL_SIZE
from src.entities.base import AbstractObstacle


class RockObstacle(AbstractObstacle):
    """Solid rock — instantly kills the snake."""

    @property
    def passable(self) -> bool:
        return False

    def draw(self, surface: pygame.Surface) -> None:
        from src.core.asset_manager import AssetManager
        gx, gy = self._pos
        surface.blit(AssetManager.instance().rock, (gx * CELL_SIZE, gy * CELL_SIZE))


class BushObstacle(AbstractObstacle):
    """Dense bush — instantly kills the snake."""

    @property
    def passable(self) -> bool:
        return False

    def draw(self, surface: pygame.Surface) -> None:
        from src.core.asset_manager import AssetManager
        gx, gy = self._pos
        surface.blit(AssetManager.instance().bush, (gx * CELL_SIZE, gy * CELL_SIZE))


class LogObstacle(AbstractObstacle):
    """Fallen log — snake can pass over it (passable=True)."""

    @property
    def passable(self) -> bool:
        return True

    def draw(self, surface: pygame.Surface) -> None:
        from src.core.asset_manager import AssetManager
        gx, gy = self._pos
        px, py = gx * CELL_SIZE, gy * CELL_SIZE
        surface.blit(AssetManager.instance().log, (px, py))
        # Green tint hint — log is passable
        hint = pygame.Surface((CELL_SIZE, CELL_SIZE), pygame.SRCALPHA)
        hint.fill((100, 255, 80, 38))
        surface.blit(hint, (px, py))
