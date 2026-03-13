"""
patterns/observer.py
─────────────────────────────────────────────────────────────
Design Pattern: Observer  (Behavioural)

Used by: ScoreSystem, SoundSystem, HUD — all subscribe to
GameEventBus and react when the Snake eats food, dies, etc.

SOLID alignment:
  • OCP — new subscribers added without touching publishers
  • DIP — both sides depend on the EventBus abstraction
"""
from __future__ import annotations
from abc import ABC, abstractmethod
from enum import Enum, auto
from typing import Any


class GameEvent(Enum):
    FOOD_EATEN        = auto()
    GOLDEN_EATEN      = auto()
    SNAKE_DIED        = auto()
    NEW_RECORD        = auto()
    LEVEL_UP          = auto()
    GOLDEN_SPAWNED    = auto()
    GOLDEN_EXPIRED    = auto()


class IEventSubscriber(ABC):
    """Abstract subscriber — Dependency Inversion boundary."""
    @abstractmethod
    def on_event(self, event: GameEvent, payload: Any = None) -> None: ...


class EventBus:
    """
    Singleton event bus (Creational + Behavioural).
    Publishers call  bus.publish(event)
    Subscribers call bus.subscribe(event, handler)
    """
    _instance: "EventBus | None" = None

    def __new__(cls) -> "EventBus":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._handlers: dict[GameEvent, list[IEventSubscriber]] = {}
        return cls._instance

    @classmethod
    def reset(cls) -> None:
        """Clear singleton — needed between game sessions in tests."""
        cls._instance = None

    def subscribe(self, event: GameEvent, subscriber: IEventSubscriber) -> None:
        self._handlers.setdefault(event, []).append(subscriber)

    def unsubscribe(self, event: GameEvent, subscriber: IEventSubscriber) -> None:
        if event in self._handlers:
            self._handlers[event] = [s for s in self._handlers[event] if s is not subscriber]

    def publish(self, event: GameEvent, payload: Any = None) -> None:
        for sub in self._handlers.get(event, []):
            sub.on_event(event, payload)
