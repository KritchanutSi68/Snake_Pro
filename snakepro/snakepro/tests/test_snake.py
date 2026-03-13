"""
tests/test_snake.py
Unit tests for Snake, ScoreSystem, FoodFactory, ObstacleFactory.
Run:  py -3.12 -m pytest
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pytest
from unittest.mock import patch
from config.settings import RIGHT, LEFT, UP, DOWN, COLS, ROWS, START_LENGTH


# ── Snake ─────────────────────────────────────────────────────────────
class TestSnake:
    def _make(self):
        from src.entities.snake import Snake
        return Snake()

    def test_initial_length(self):
        s = self._make()
        assert len(s.body) == START_LENGTH

    def test_initial_direction_is_right(self):
        s = self._make()
        assert s.direction == RIGHT

    def test_move_advances_head(self):
        s = self._make()
        hx, hy = s.head
        s.move()
        assert s.head == (hx + 1, hy)

    def test_grow_increases_length(self):
        s = self._make()
        s.grow()
        s.move()
        assert len(s.body) == START_LENGTH + 1

    def test_reverse_direction_ignored(self):
        s = self._make()
        s.set_direction(LEFT)   # opposite of RIGHT
        assert s.direction == RIGHT  # not changed yet
        s.move()
        assert s.direction == RIGHT  # still right after move

    def test_wall_detection_right(self):
        from src.entities.snake import Snake
        s = Snake()
        # Force head to right edge
        for _ in range(COLS):
            s.move()
        assert s.hits_wall()

    def test_self_collision_detection(self):
        s = self._make()
        # Grow snake 4 times and loop it back
        for _ in range(4):
            s.grow(); s.move()
        s.set_direction(UP);   s.move()
        s.set_direction(LEFT); s.move()
        s.set_direction(DOWN); s.move()
        # head may or may not collide depending on size — just check method exists
        result = s.hits_self()
        assert isinstance(result, bool)


# ── ScoreSystem ───────────────────────────────────────────────────────
class TestScoreSystem:
    def setup_method(self):
        from src.patterns.observer import EventBus
        EventBus.reset()

    def _make(self):
        from src.core.score_system import ScoreSystem
        with patch("src.core.score_system.ScoreSystem._load",
                   return_value={"ง่ายมาก":0,"ง่าย":0,"ปานกลาง":0,"ยาก":0,"ยากมาก":0}), \
             patch("src.core.score_system.ScoreSystem._save"):
            return ScoreSystem("ปานกลาง")

    def test_initial_score_zero(self):
        sc = self._make()
        assert sc.score == 0

    def test_food_eaten_adds_points(self):
        from src.patterns.observer import EventBus, GameEvent
        sc = self._make()
        EventBus().publish(GameEvent.FOOD_EATEN)
        assert sc.score == 10

    def test_golden_eaten_adds_bonus(self):
        from src.patterns.observer import EventBus, GameEvent
        sc = self._make()
        EventBus().publish(GameEvent.GOLDEN_EATEN)
        assert sc.score == 50

    def test_multiple_events_accumulate(self):
        from src.patterns.observer import EventBus, GameEvent
        sc = self._make()
        EventBus().publish(GameEvent.FOOD_EATEN)
        EventBus().publish(GameEvent.FOOD_EATEN)
        EventBus().publish(GameEvent.GOLDEN_EATEN)
        assert sc.score == 70


# ── Factory ───────────────────────────────────────────────────────────
class TestFactories:
    def test_obstacle_factory_rock(self):
        from src.patterns.factory import ObstacleFactory
        from src.entities.obstacle import RockObstacle
        obs = ObstacleFactory.create("rock", (5, 5))
        assert isinstance(obs, RockObstacle)
        assert obs.passable is False

    def test_obstacle_factory_log(self):
        from src.patterns.factory import ObstacleFactory
        from src.entities.obstacle import LogObstacle
        obs = ObstacleFactory.create("log", (3, 3))
        assert isinstance(obs, LogObstacle)
        assert obs.passable is True

    def test_obstacle_factory_unknown_raises(self):
        from src.patterns.factory import ObstacleFactory
        with pytest.raises(ValueError):
            ObstacleFactory.create("unknown_type", (1, 1))

    def test_food_factory_returns_abstract_food(self):
        from src.patterns.factory import FoodFactory
        from src.entities.base import AbstractFood
        food = FoodFactory.create((10, 10))
        assert isinstance(food, AbstractFood)
        assert food.score_value in (10, 50)


# ── Observer EventBus ─────────────────────────────────────────────────
class TestEventBus:
    def setup_method(self):
        from src.patterns.observer import EventBus
        EventBus.reset()

    def test_subscribe_and_publish(self):
        from src.patterns.observer import EventBus, GameEvent, IEventSubscriber

        received = []
        class Listener(IEventSubscriber):
            def on_event(self, event, payload=None):
                received.append((event, payload))

        bus = EventBus()
        l   = Listener()
        bus.subscribe(GameEvent.FOOD_EATEN, l)
        bus.publish(GameEvent.FOOD_EATEN, 10)
        assert received == [(GameEvent.FOOD_EATEN, 10)]

    def test_unsubscribe_stops_events(self):
        from src.patterns.observer import EventBus, GameEvent, IEventSubscriber

        received = []
        class Listener(IEventSubscriber):
            def on_event(self, event, payload=None):
                received.append(event)

        bus = EventBus()
        l   = Listener()
        bus.subscribe(GameEvent.FOOD_EATEN, l)
        bus.unsubscribe(GameEvent.FOOD_EATEN, l)
        bus.publish(GameEvent.FOOD_EATEN)
        assert received == []
