"""
core/game.py
─────────────────────────────────────────────────────────────
Design Pattern: State (Context)  +  Facade (single entry point)

The Game class:
  • owns the pygame window & clock  (SRP: lifecycle)
  • delegates every frame to self._state  (OCP, SRP)
  • rebuilds subsystems on new_session()   (Composition)
  • never contains if/elif for game phases  (State pattern)
"""
from __future__ import annotations
import pygame
from config.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, WINDOW_TITLE,
    DIFF_KEYS, DIFFICULTIES,
)
from src.core.asset_manager import AssetManager
from src.patterns.observer import EventBus
from src.patterns.state import AbstractGameState
from src.entities.snake import Snake
from src.systems.world_system import WorldSystem
from src.systems.food_system import FoodSystem
from src.core.score_system import ScoreSystem


class Game:
    """
    Facade + State Context.
    Public attributes are accessed by State objects via self._ctx.
    """

    def __init__(self) -> None:
        pygame.init()
        self.screen    = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)
        self.clock     = pygame.time.Clock()
        self.tick      = 0

        AssetManager.instance()       # warm up asset cache

        # Difficulty selection
        self.diff_idx  = 2            # default: ปานกลาง
        self.diff_key  = DIFF_KEYS[self.diff_idx]

        # Shared subsystems (rebuilt per session)
        self.snake:       Snake
        self.world:       WorldSystem
        self.food_sys:    FoodSystem
        self.score_sys:   ScoreSystem
        self.fps:         float
        self.speed_level: int

        self._build_placeholder_world()

        # Start in START state
        from src.core.states import StartState
        self._state: AbstractGameState = StartState(self)

    def _build_placeholder_world(self) -> None:
        """Light world used on start/difficulty screens (no obstacles)."""
        placeholder_snake = Snake()
        self.world     = WorldSystem("ง่ายมาก", placeholder_snake.body)
        self.food_sys  = FoodSystem()
        self.score_sys = ScoreSystem(self.diff_key)
        self.snake     = placeholder_snake
        self.fps       = float(DIFFICULTIES[self.diff_key]["fps"])
        self.speed_level = 1

    # ── State transitions ─────────────────────────────────────────────
    def transition(self, new_state: AbstractGameState) -> None:
        self._state.on_exit()
        self._state = new_state
        self._state.on_enter()

    # ── Session init ──────────────────────────────────────────────────
    def new_session(self) -> None:
        """Reset all subsystems for a fresh game."""
        EventBus.reset()              # clear observer subscriptions
        self.snake     = Snake()
        self.world     = WorldSystem(self.diff_key, self.snake.body)
        self.food_sys  = FoodSystem()
        self.score_sys = ScoreSystem(self.diff_key)
        occupied       = self.world.all_positions() | set(self.snake.body)
        self.food_sys.spawn(occupied)
        cfg            = DIFFICULTIES[self.diff_key]
        self.fps       = float(cfg["fps"])
        self.speed_level = 1

    # ── Main loop ─────────────────────────────────────────────────────
    def run(self) -> None:
        while True:
            self.tick += 1
            events = pygame.event.get()
            for ev in events:
                if ev.type == pygame.QUIT:
                    pygame.quit()
                    import sys; sys.exit()

            self._state.handle_events(events)
            self._state.update()
            self._state.draw(self.screen)
            pygame.display.flip()
            self.clock.tick(self.fps)
