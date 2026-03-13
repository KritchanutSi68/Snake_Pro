"""
config/settings.py
All game constants — single source of truth (no magic numbers in game code).
"""
from __future__ import annotations

# ── Window ────────────────────────────────────────────────────────────
WINDOW_TITLE  = "🐍 Snake Pro — OOP Edition"
SCREEN_WIDTH  = 800
SCREEN_HEIGHT = 640
CELL_SIZE     = 32
COLS          = SCREEN_WIDTH  // CELL_SIZE   # 25
ROWS          = SCREEN_HEIGHT // CELL_SIZE   # 20

# ── Directions (dx, dy) ────────────────────────────────────────────────
UP    = ( 0, -1)
DOWN  = ( 0,  1)
LEFT  = (-1,  0)
RIGHT = ( 1,  0)
OPPOSITE: dict[tuple[int,int], tuple[int,int]] = {
    UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT,
}

# ── Colors ─────────────────────────────────────────────────────────────
C_BG       = (20,  45,  20)
C_GRID     = (30,  60,  30)
C_UI_BG    = (8,   22,   8)
C_TEXT     = (225, 238, 205)
C_DIM      = (120, 155, 100)
C_SCORE    = (255, 218,  55)
C_BEST     = ( 90, 215, 255)
C_BORDER   = ( 55,  95,  45)
C_DANGER   = (255,  72,  72)
C_GOLD     = (255, 200,  30)
C_NEW_REC  = (255, 230,  80)

# Difficulty palette
C_VERY_EASY = ( 80, 220, 120)
C_EASY      = (150, 230, 100)
C_MEDIUM    = (255, 200,  50)
C_HARD      = (255, 120,  40)
C_VERY_HARD = (255,  55,  55)

# ── Obstacle kinds ─────────────────────────────────────────────────────
OBS_ROCK = "rock"
OBS_BUSH = "bush"
OBS_LOG  = "log"   # passable

# ── Food ───────────────────────────────────────────────────────────────
FOOD_SCORE         = 10
GOLDEN_SCORE       = 50
GOLDEN_PROBABILITY = 0.12   # 12 % chance per spawn
GOLDEN_LIFETIME    = 300    # frames until golden disappears

# ── Snake ──────────────────────────────────────────────────────────────
START_LENGTH = 4

# ── Persistence ────────────────────────────────────────────────────────
SCORE_FILE = "highscores.json"

# ── Difficulty table ───────────────────────────────────────────────────
DIFFICULTIES: dict[str, dict] = {
    "ง่ายมาก": dict(
        label="ง่ายมาก", label_en="Very Easy",
        fps=6,  speed_inc=0.04, obstacles=0,
        rock_r=0.5, bush_r=0.3, log_r=0.2, color=C_VERY_EASY,
    ),
    "ง่าย": dict(
        label="ง่าย", label_en="Easy",
        fps=8,  speed_inc=0.10, obstacles=8,
        rock_r=0.4, bush_r=0.35, log_r=0.25, color=C_EASY,
    ),
    "ปานกลาง": dict(
        label="ปานกลาง", label_en="Medium",
        fps=10, speed_inc=0.25, obstacles=16,
        rock_r=0.4, bush_r=0.35, log_r=0.25, color=C_MEDIUM,
    ),
    "ยาก": dict(
        label="ยาก", label_en="Hard",
        fps=14, speed_inc=0.45, obstacles=26,
        rock_r=0.45, bush_r=0.35, log_r=0.20, color=C_HARD,
    ),
    "ยากมาก": dict(
        label="ยากมาก", label_en="Very Hard",
        fps=18, speed_inc=0.70, obstacles=38,
        rock_r=0.50, bush_r=0.30, log_r=0.20, color=C_VERY_HARD,
    ),
}
DIFF_KEYS = list(DIFFICULTIES.keys())
