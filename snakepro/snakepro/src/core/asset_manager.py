"""
core/asset_manager.py
─────────────────────────────────────────────────────────────
Design Pattern: Singleton + Flyweight (shared surface cache)

SRP  — loading/caching responsibility isolated here
DIP  — rest of code imports AssetManager, not pygame directly
"""
from __future__ import annotations
import os
import pygame
from config.settings import CELL_SIZE

_IMAGES_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
    "assets", "images",
)


def _load(name: str, size: tuple[int, int] | None = None) -> pygame.Surface:
    path = os.path.join(_IMAGES_DIR, name)
    surf = pygame.image.load(path).convert_alpha()
    return pygame.transform.smoothscale(surf, size) if size else surf


class AssetManager:
    """Singleton — call AssetManager.instance() after pygame.init()."""

    _inst: "AssetManager | None" = None

    def __init__(self) -> None:
        S = CELL_SIZE
        # Sprites
        self.grass        = _load("grass.png",        (S, S))
        self.snake_head   = _load("snake_head.png",   (S, S))
        self.snake_body   = _load("snake_body.png",   (S, S))
        self.snake_tail   = _load("snake_tail.png",   (S, S))
        self.snake_corner = _load("snake_corner.png", (S, S))
        self.apple        = _load("apple.png",        (S, S))
        self.golden_apple = _load("golden_apple.png", (S, S))
        self.rock         = _load("rock.png",         (S, S))
        self.bush         = _load("bush.png",         (S, S))
        self.log          = _load("log.png",          (S, S))
        self.overlay      = _load("overlay.png")

        # Pre-rotated snake head variants (generated sprite faces RIGHT)
        self.head: dict[tuple[int,int], pygame.Surface] = {}
        from config.settings import RIGHT, UP, LEFT, DOWN
        self.head[RIGHT] = self.snake_head
        self.head[UP]    = pygame.transform.rotate(self.snake_head,  90)
        self.head[LEFT]  = pygame.transform.rotate(self.snake_head, 180)
        self.head[DOWN]  = pygame.transform.rotate(self.snake_head, 270)

        # Fonts
        pygame.font.init()
        self.font_huge   = pygame.font.SysFont("consolas", 64, bold=True)
        self.font_large  = pygame.font.SysFont("consolas", 36, bold=True)
        self.font_medium = pygame.font.SysFont("consolas", 24, bold=True)
        self.font_small  = pygame.font.SysFont("consolas", 17)
        # Thai-compatible font (falls back gracefully)
        for name in ("tahoma", "leelawadee", "segoe ui", None):
            try:
                self.font_thai = (
                    pygame.font.SysFont(name, 26)
                    if name else pygame.font.Font(None, 26)
                )
                break
            except Exception:
                continue

        # Grass surface cache (built once per resolution)
        self._grass_bg: pygame.Surface | None = None

    @classmethod
    def instance(cls) -> "AssetManager":
        if cls._inst is None:
            cls._inst = cls()
        return cls._inst

    @classmethod
    def reset(cls) -> None:
        cls._inst = None

    def grass_background(self, w: int, h: int) -> pygame.Surface:
        """Return (and cache) a tiled grass surface."""
        if self._grass_bg is None:
            surf = pygame.Surface((w, h))
            tw, th = self.grass.get_size()
            for gy in range(0, h, th):
                for gx in range(0, w, tw):
                    surf.blit(self.grass, (gx, gy))
            self._grass_bg = surf
        return self._grass_bg
