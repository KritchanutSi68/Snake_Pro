"""
patterns/state.py
─────────────────────────────────────────────────────────────
Design Pattern: State  (Behavioural)

Each screen / game phase is a concrete State that implements
handle_events(), update(), draw().

The Game class is the Context — it delegates every frame to
self._state.handle_events / update / draw without any if/elif chains.

SOLID alignment:
  • OCP  — add new states without touching Game
  • SRP  — each state owns its own logic
  • LSP  — all states are substitutable for AbstractGameState
"""
from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pygame
    from src.core.game import Game


class AbstractGameState(ABC):
    """Base state — Liskov-safe interface every state must honour."""

    def __init__(self, ctx: "Game") -> None:
        self._ctx = ctx

    @abstractmethod
    def handle_events(self, events: list["pygame.event.Event"]) -> None: ...

    @abstractmethod
    def update(self) -> None: ...

    @abstractmethod
    def draw(self, surface: "pygame.Surface") -> None: ...

    # Optional lifecycle hooks
    def on_enter(self) -> None: pass
    def on_exit(self)  -> None: pass
