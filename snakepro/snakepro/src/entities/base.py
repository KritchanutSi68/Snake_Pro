"""
entities/base.py
─────────────────────────────────────────────────────────────
OOP  — Abstraction & Encapsulation
SOLID DIP — game systems depend on these abstractions, not concretions
ISP  — separate Drawable / Updatable / Collidable interfaces
"""
from __future__ import annotations
from abc import ABC, abstractmethod
import pygame


class Drawable(ABC):
    """Any entity that can render itself."""
    @abstractmethod
    def draw(self, surface: pygame.Surface) -> None: ...


class Updatable(ABC):
    """Any entity that advances its state each tick."""
    @abstractmethod
    def update(self) -> None: ...


class Collidable(ABC):
    """Any entity that has a grid position used for collision."""
    @property
    @abstractmethod
    def position(self) -> tuple[int, int]: ...

    @property
    @abstractmethod
    def passable(self) -> bool: ...


class AbstractFood(Drawable, Updatable, Collidable):
    """Base class for all food types — Template Method for draw."""

    def __init__(self, pos: tuple[int, int]) -> None:
        self._pos   = pos
        self._tick  = 0

    @property
    def position(self) -> tuple[int, int]:
        return self._pos

    @property
    def passable(self) -> bool:
        return False

    @property
    @abstractmethod
    def score_value(self) -> int: ...

    @property
    @abstractmethod
    def is_expired(self) -> bool: ...

    def update(self) -> None:
        self._tick += 1

    # Template Method — subclasses override _get_sprite and _get_glow_color
    def draw(self, surface: pygame.Surface) -> None:
        from config.settings import CELL_SIZE
        import math
        gx, gy = self._pos
        cx = gx * CELL_SIZE + CELL_SIZE // 2
        cy = gy * CELL_SIZE + CELL_SIZE // 2
        pulse  = 0.12 * math.sin(self._tick * 0.16)
        size   = max(8, int(CELL_SIZE * (0.88 + pulse)))
        sprite = self._get_sprite(size)
        # Glow
        glow = pygame.Surface((CELL_SIZE * 2, CELL_SIZE * 2), pygame.SRCALPHA)
        gc   = self._get_glow_color()
        for r in range(size // 2 + 8, size // 2, -2):
            a = max(0, 55 - (r - size // 2) * 9)
            pygame.draw.circle(glow, (*gc, a), (CELL_SIZE, CELL_SIZE), r)
        surface.blit(glow, (cx - CELL_SIZE, cy - CELL_SIZE))
        rect = sprite.get_rect(center=(cx, cy))
        surface.blit(sprite, rect)

    @abstractmethod
    def _get_sprite(self, size: int) -> pygame.Surface: ...

    @abstractmethod
    def _get_glow_color(self) -> tuple[int, int, int]: ...


class AbstractObstacle(Drawable, Collidable):
    """Base class for obstacles — polymorphic draw & collision."""

    def __init__(self, pos: tuple[int, int]) -> None:
        self._pos = pos

    @property
    def position(self) -> tuple[int, int]:
        return self._pos
