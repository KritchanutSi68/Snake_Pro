"""
core/score_system.py
─────────────────────────────────────────────────────────────
SRP  — score arithmetic & persistence lives here only
OCP  — subscribes to EventBus; adding new score events needs no change
DIP  — depends on IEventSubscriber abstraction

Design Pattern: Observer (subscriber side)
"""
from __future__ import annotations
import json, os
from typing import Any
from config.settings import (
    FOOD_SCORE, GOLDEN_SCORE, SCORE_FILE, DIFF_KEYS,
)
from src.patterns.observer import EventBus, GameEvent, IEventSubscriber


def _score_path() -> str:
    base = os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)
    )))
    return os.path.join(base, SCORE_FILE)


class ScoreSystem(IEventSubscriber):
    """
    Tracks current score and manages persistent high-score file.
    Subscribes to FOOD_EATEN / GOLDEN_EATEN events via EventBus.
    """

    def __init__(self, diff_key: str) -> None:
        self._diff_key    = diff_key
        self.score        = 0
        self.new_record   = False
        self._high_scores = self._load()

        bus = EventBus()
        bus.subscribe(GameEvent.FOOD_EATEN,   self)
        bus.subscribe(GameEvent.GOLDEN_EATEN, self)
        bus.subscribe(GameEvent.SNAKE_DIED,   self)

    # ── IEventSubscriber ──────────────────────────────────────────────
    def on_event(self, event: GameEvent, payload: Any = None) -> None:
        if event == GameEvent.FOOD_EATEN:
            self.score += FOOD_SCORE
        elif event == GameEvent.GOLDEN_EATEN:
            self.score += GOLDEN_SCORE
        elif event == GameEvent.SNAKE_DIED:
            self._try_save_record()

    # ── Public API ────────────────────────────────────────────────────
    @property
    def best(self) -> int:
        return self._high_scores.get(self._diff_key, 0)

    def all_bests(self) -> dict[str, int]:
        return dict(self._high_scores)

    # ── Internal ──────────────────────────────────────────────────────
    def _try_save_record(self) -> None:
        if self.score > self.best:
            self._high_scores[self._diff_key] = self.score
            self.new_record = True
            self._save()
            EventBus().publish(GameEvent.NEW_RECORD, self.score)

    @staticmethod
    def _load() -> dict[str, int]:
        try:
            with open(_score_path(), encoding="utf-8") as f:
                data = json.load(f)
            return {k: data.get(k, 0) for k in DIFF_KEYS}
        except (FileNotFoundError, json.JSONDecodeError):
            return {k: 0 for k in DIFF_KEYS}

    def _save(self) -> None:
        try:
            with open(_score_path(), "w", encoding="utf-8") as f:
                json.dump(self._high_scores, f, ensure_ascii=False, indent=2)
        except OSError:
            pass
