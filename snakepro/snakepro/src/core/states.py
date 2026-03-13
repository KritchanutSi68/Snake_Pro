"""
core/states.py
─────────────────────────────────────────────────────────────
Design Pattern: State  (Behavioural) — concrete implementations
Each class is a full game phase; the Game context just delegates.

OCP  — new states never require edits to Game
LSP  — all states honour AbstractGameState interface
SRP  — each state manages only its own logic
"""
from __future__ import annotations
import pygame
import sys
from config.settings import (
    DIFF_KEYS, DIFFICULTIES, UP, DOWN, LEFT, RIGHT,
)
from src.patterns.state import AbstractGameState
from src.patterns.observer import EventBus, GameEvent
from src.entities.snake import Snake
from src.systems.world_system import WorldSystem
from src.systems.food_system import FoodSystem
from src.core.score_system import ScoreSystem
from src.ui.hud import (
    draw_start, draw_difficulty, draw_hud,
    draw_pause, draw_game_over,
)
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from src.core.game import Game


# ── StartState ─────────────────────────────────────────────────────────
class StartState(AbstractGameState):
    def handle_events(self, events: list[pygame.event.Event]) -> None:
        for ev in events:
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_SPACE:
                    self._ctx.transition(DifficultyState(self._ctx))
                elif ev.key == pygame.K_q:
                    _quit()

    def update(self) -> None: pass

    def draw(self, surface: pygame.Surface) -> None:
        self._ctx.world.draw(surface)
        draw_start(surface, self._ctx.score_sys.all_bests())


# ── DifficultyState ────────────────────────────────────────────────────
class DifficultyState(AbstractGameState):
    def handle_events(self, events: list[pygame.event.Event]) -> None:
        for ev in events:
            if ev.type == pygame.KEYDOWN:
                k = ev.key
                if k == pygame.K_q:
                    _quit()
                elif k in (pygame.K_LEFT, pygame.K_a):
                    self._ctx.diff_idx = (self._ctx.diff_idx - 1) % len(DIFF_KEYS)
                    self._ctx.diff_key = DIFF_KEYS[self._ctx.diff_idx]
                elif k in (pygame.K_RIGHT, pygame.K_d):
                    self._ctx.diff_idx = (self._ctx.diff_idx + 1) % len(DIFF_KEYS)
                    self._ctx.diff_key = DIFF_KEYS[self._ctx.diff_idx]
                elif k == pygame.K_SPACE:
                    self._ctx.new_session()
                    self._ctx.transition(PlayingState(self._ctx))
                elif k == pygame.K_ESCAPE:
                    self._ctx.transition(StartState(self._ctx))

    def update(self) -> None: pass

    def draw(self, surface: pygame.Surface) -> None:
        self._ctx.world.draw(surface)
        draw_difficulty(surface, self._ctx.diff_idx,
                        self._ctx.score_sys.all_bests(), self._ctx.tick)


# ── PlayingState ───────────────────────────────────────────────────────
class PlayingState(AbstractGameState):
    def handle_events(self, events: list[pygame.event.Event]) -> None:
        for ev in events:
            if ev.type == pygame.KEYDOWN:
                k = ev.key
                if k == pygame.K_q:
                    _quit()
                elif k in (pygame.K_UP,    pygame.K_w): self._ctx.snake.set_direction(UP)
                elif k in (pygame.K_DOWN,  pygame.K_s): self._ctx.snake.set_direction(DOWN)
                elif k in (pygame.K_LEFT,  pygame.K_a): self._ctx.snake.set_direction(LEFT)
                elif k in (pygame.K_RIGHT, pygame.K_d): self._ctx.snake.set_direction(RIGHT)
                elif k == pygame.K_p:
                    self._ctx.transition(PausedState(self._ctx))

    def update(self) -> None:
        ctx = self._ctx
        occupied = ctx.world.all_positions() | set(ctx.snake.body)
        ctx.food_sys.update(occupied)
        ctx.snake.move()

        head = ctx.snake.head
        if ctx.snake.hits_wall() or ctx.snake.hits_self():
            self._die()
            return
        if head in ctx.world.solid_positions():
            self._die()
            return

        gained = ctx.food_sys.check_eaten(head, ctx.world.all_positions() | set(ctx.snake.body))
        if gained:
            ctx.snake.grow()
            ctx.speed_level = 1 + ctx.score_sys.score // 50
            cfg  = DIFFICULTIES[ctx.diff_key]
            ctx.fps = cfg["fps"] + (ctx.speed_level - 1) * cfg["speed_inc"]

    def _die(self) -> None:
        EventBus().publish(GameEvent.SNAKE_DIED)
        self._ctx.transition(GameOverState(self._ctx))

    def draw(self, surface: pygame.Surface) -> None:
        ctx = self._ctx
        ctx.world.draw(surface)
        ctx.food_sys.draw(surface)
        ctx.snake.draw(surface)
        draw_hud(surface,
                 ctx.score_sys.score, ctx.score_sys.best,
                 ctx.diff_key, ctx.speed_level, ctx.snake.length)


# ── PausedState ────────────────────────────────────────────────────────
class PausedState(AbstractGameState):
    def handle_events(self, events: list[pygame.event.Event]) -> None:
        for ev in events:
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_p:
                    self._ctx.transition(PlayingState(self._ctx))
                elif ev.key == pygame.K_q:
                    _quit()

    def update(self) -> None: pass

    def draw(self, surface: pygame.Surface) -> None:
        ctx = self._ctx
        ctx.world.draw(surface)
        ctx.food_sys.draw(surface)
        ctx.snake.draw(surface)
        draw_hud(surface,
                 ctx.score_sys.score, ctx.score_sys.best,
                 ctx.diff_key, ctx.speed_level, ctx.snake.length)
        draw_pause(surface)


# ── GameOverState ──────────────────────────────────────────────────────
class GameOverState(AbstractGameState):
    def handle_events(self, events: list[pygame.event.Event]) -> None:
        for ev in events:
            if ev.type == pygame.KEYDOWN:
                k = ev.key
                if k == pygame.K_q:
                    _quit()
                elif k == pygame.K_SPACE:
                    self._ctx.transition(DifficultyState(self._ctx))
                elif k == pygame.K_r:
                    self._ctx.new_session()
                    self._ctx.transition(PlayingState(self._ctx))

    def update(self) -> None: pass

    def draw(self, surface: pygame.Surface) -> None:
        ctx = self._ctx
        ctx.world.draw(surface)
        draw_game_over(surface,
                       ctx.score_sys.score,
                       ctx.score_sys.best,
                       ctx.diff_key,
                       ctx.score_sys.new_record)


def _quit() -> None:
    pygame.quit()
    sys.exit()
