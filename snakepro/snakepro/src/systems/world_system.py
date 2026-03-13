"""
systems/world_system.py
─────────────────────────────────────────────────────────────
SRP  — obstacle layout & grass rendering separated from game logic
OCP  — obstacle mix can be changed via config, no code change needed
Composition — WorldSystem owns a list of AbstractObstacle
"""
from __future__ import annotations
import random
import pygame
from config.settings import (
    COLS, ROWS, CELL_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT,
    DIFFICULTIES, OBS_ROCK, OBS_BUSH, OBS_LOG,
)
from src.entities.base import AbstractObstacle
from src.patterns.factory import ObstacleFactory


class WorldSystem:
    """
    Manages grass background and obstacle grid.
    Uses ObstacleFactory (Factory Pattern) to create obstacle entities.
    """

    def __init__(self, diff_key: str,
                 snake_body: list[tuple[int,int]]) -> None:
        self._obstacles: list[AbstractObstacle] = []
        self._place(diff_key, snake_body)

    # ── Obstacle generation ───────────────────────────────────────────
    def _place(self, diff_key: str, snake_body: list[tuple[int,int]]) -> None:
        cfg   = DIFFICULTIES[diff_key]
        count = cfg["obstacles"]
        if count == 0:
            return

        # Build forbidden zone (snake start + 3-cell halo + borders)
        forbidden: set[tuple[int,int]] = set(snake_body)
        hx, hy = snake_body[0]
        for dx in range(-3, 4):
            for dy in range(-3, 4):
                forbidden.add((hx + dx, hy + dy))
        for x in range(COLS):
            forbidden.add((x, 0)); forbidden.add((x, ROWS - 1))
        for y in range(ROWS):
            forbidden.add((0, y)); forbidden.add((COLS - 1, y))

        pool = [
            (x, y) for x in range(1, COLS - 1)
                   for y in range(1, ROWS - 1)
                   if (x, y) not in forbidden
        ]
        random.shuffle(pool)
        chosen = pool[:count]

        r_n = int(count * cfg["rock_r"])
        b_n = int(count * cfg["bush_r"])

        for i, pos in enumerate(chosen):
            if   i < r_n:        kind = OBS_ROCK
            elif i < r_n + b_n:  kind = OBS_BUSH
            else:                kind = OBS_LOG
            self._obstacles.append(ObstacleFactory.create(kind, pos))

    # ── Accessors ─────────────────────────────────────────────────────
    def solid_positions(self) -> set[tuple[int,int]]:
        return {o.position for o in self._obstacles if not o.passable}

    def all_positions(self) -> set[tuple[int,int]]:
        return {o.position for o in self._obstacles}

    # ── Drawable ──────────────────────────────────────────────────────
    def draw(self, surface: pygame.Surface) -> None:
        from src.core.asset_manager import AssetManager
        surface.blit(
            AssetManager.instance().grass_background(SCREEN_WIDTH, SCREEN_HEIGHT),
            (0, 0),
        )
        for obs in self._obstacles:
            obs.draw(surface)
