"""
entities/snake.py
─────────────────────────────────────────────────────────────
OOP  — Encapsulation (private state, public API)
       Composition with AssetManager (not inheritance)
SRP  — Snake only manages movement, growth, and rendering
"""
from __future__ import annotations
import pygame
from config.settings import (
    COLS, ROWS, CELL_SIZE, RIGHT, UP, LEFT, DOWN,
    START_LENGTH, OPPOSITE,
)
from src.entities.base import Drawable

_DIR_ANGLE: dict[tuple[int,int], int] = {
    RIGHT: 0, UP: 90, LEFT: 180, DOWN: 270,
}
_CORNER_ANGLE: dict[tuple[tuple[int,int],tuple[int,int]], int] = {
    (RIGHT, DOWN): 0,   (UP,    LEFT): 0,
    (RIGHT, UP):   90,  (DOWN,  LEFT): 90,
    (LEFT,  UP):   180, (DOWN,  RIGHT):180,
    (LEFT,  DOWN): 270, (UP,    RIGHT):270,
}


class Snake(Drawable):
    """
    Encapsulates snake body, direction queue, and sprite rendering.
    Exposes only what the game loop needs.
    """

    def __init__(self) -> None:
        self._reset()

    def _reset(self) -> None:
        cx, cy = COLS // 2, ROWS // 2
        self._body: list[tuple[int,int]] = [
            (cx - i, cy) for i in range(START_LENGTH)
        ]
        self._direction  = RIGHT
        self._next_dir   = RIGHT
        self._grew       = False

    # ── Public API ────────────────────────────────────────────────────
    def set_direction(self, d: tuple[int,int]) -> None:
        """Ignore reverse-direction inputs."""
        if d != OPPOSITE.get(self._direction):
            self._next_dir = d

    def move(self) -> None:
        self._direction = self._next_dir
        hx, hy = self._body[0]
        new_head = (hx + self._direction[0], hy + self._direction[1])
        self._body.insert(0, new_head)
        if not self._grew:
            self._body.pop()
        self._grew = False

    def grow(self) -> None:
        self._grew = True

    @property
    def head(self) -> tuple[int,int]:
        return self._body[0]

    @property
    def body(self) -> list[tuple[int,int]]:
        return list(self._body)   # defensive copy

    @property
    def direction(self) -> tuple[int,int]:
        return self._direction

    @property
    def length(self) -> int:
        return len(self._body)

    def hits_wall(self) -> bool:
        x, y = self._body[0]
        return x < 0 or x >= COLS or y < 0 or y >= ROWS

    def hits_self(self) -> bool:
        return self._body[0] in self._body[1:]

    # ── Drawable ──────────────────────────────────────────────────────
    def draw(self, surface: pygame.Surface) -> None:
        from src.core.asset_manager import AssetManager
        am = AssetManager.instance()
        n  = len(self._body)

        for i, (gx, gy) in enumerate(self._body):
            px, py = gx * CELL_SIZE, gy * CELL_SIZE

            if i == 0:
                surface.blit(am.head[self._direction], (px, py))

            elif i == n - 1:
                prev = self._body[i - 1]
                tail_dir = (gx - prev[0], gy - prev[1])
                angle = _DIR_ANGLE.get(tail_dir, 0)
                tail  = pygame.transform.rotate(am.snake_tail, angle)
                surface.blit(tail, (px, py))

            else:
                prev_s = self._body[i - 1]
                next_s = self._body[i + 1]
                d_in   = (gx - prev_s[0], gy - prev_s[1])
                d_out  = (next_s[0] - gx,  next_s[1] - gy)

                if d_in == d_out:
                    angle = _DIR_ANGLE.get(d_in, 0)
                    body  = pygame.transform.rotate(am.snake_body, angle)
                    surface.blit(body, (px, py))
                else:
                    angle  = _CORNER_ANGLE.get((d_in, d_out), 0)
                    corner = pygame.transform.rotate(am.snake_corner, angle)
                    surface.blit(corner, (px, py))
