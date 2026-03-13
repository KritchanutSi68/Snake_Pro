"""
ui/hud.py
─────────────────────────────────────────────────────────────
SRP  — pure rendering helpers; no game logic
ISP  — each function has a focused purpose
"""
from __future__ import annotations
import math
import pygame
from config.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE,
    DIFFICULTIES, DIFF_KEYS,
    C_UI_BG, C_BORDER, C_TEXT, C_DIM, C_SCORE, C_BEST,
    C_DANGER, C_GOLD, C_NEW_REC,
)


# ── Low-level helpers ─────────────────────────────────────────────────
def _box(surface: pygame.Surface, rect: pygame.Rect,
         alpha: int = 210, radius: int = 10) -> None:
    s = pygame.Surface(rect.size, pygame.SRCALPHA)
    pygame.draw.rect(s, (*C_UI_BG, alpha), s.get_rect(), border_radius=radius)
    pygame.draw.rect(s, (*C_BORDER, 230), s.get_rect(), 2, border_radius=radius)
    surface.blit(s, rect.topleft)


def _text(surface: pygame.Surface, font: pygame.font.Font,
          txt: str, color: tuple, cx: int, cy: int) -> None:
    surf = font.render(txt, True, color)
    surface.blit(surf, surf.get_rect(center=(cx, cy)))


def _overlay(surface: pygame.Surface, alpha: int = 170) -> None:
    ov = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    ov.fill((0, 0, 0, alpha))
    surface.blit(ov, (0, 0))


# ── HUD bar ────────────────────────────────────────────────────────────
def draw_hud(surface: pygame.Surface, score: int, best: int,
             diff_key: str, speed: int, length: int) -> None:
    from src.core.asset_manager import AssetManager
    am  = AssetManager.instance()
    fm, fs = am.font_medium, am.font_small
    diff_col = DIFFICULTIES[diff_key]["color"]

    bar = pygame.Surface((SCREEN_WIDTH, 38), pygame.SRCALPHA)
    bar.fill((5, 18, 5, 215))
    surface.blit(bar, (0, 0))
    pygame.draw.line(surface, C_BORDER, (0, 37), (SCREEN_WIDTH, 37), 1)

    items_left = [
        ("SCORE",  str(score), C_SCORE,   10),
        ("BEST",   str(best),  C_BEST,    120),
        ("LEVEL",  DIFFICULTIES[diff_key]["label_en"], diff_col, 240),
        ("SPEED",  str(speed), C_TEXT,    430),
        ("LENGTH", str(length),C_TEXT,    535),
    ]
    for label, value, col, x in items_left:
        surface.blit(fs.render(label, True, C_DIM), (x, 3))
        surface.blit(fm.render(value, True, col),   (x, 18))

    hint = fs.render("P=Pause   Q=Quit", True, C_DIM)
    surface.blit(hint, (SCREEN_WIDTH - hint.get_width() - 10, 11))


# ── Start screen ───────────────────────────────────────────────────────
def draw_start(surface: pygame.Surface, high_scores: dict[str,int]) -> None:
    from src.core.asset_manager import AssetManager
    am = AssetManager.instance()
    _overlay(surface, 165)
    cx, cy = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2
    _text(surface, am.font_huge,  "SNAKE PRO",       (80, 220, 100), cx, cy - 170)
    _text(surface, am.font_small, "OOP  ·  SOLID  ·  Design Patterns",
          C_DIM, cx, cy - 118)

    box = pygame.Rect(cx - 240, cy - 98, 480, 172)
    _box(surface, box)
    _text(surface, am.font_medium, "HIGH SCORES", C_BEST, cx, cy - 76)
    for i, key in enumerate(DIFF_KEYS):
        d = DIFFICULTIES[key]
        label = f"{d['label_en']:<12}  {high_scores.get(key, 0):>6}"
        _text(surface, am.font_small, label, d["color"], cx, cy - 50 + i * 22)

    _text(surface, am.font_large,  "PRESS  SPACE  TO  START", C_TEXT, cx, cy + 96)
    _text(surface, am.font_small,
          "Arrow/WASD  ·  P=Pause  ·  Q=Quit  ·  ESC=Back",
          C_DIM, cx, cy + 134)


# ── Difficulty screen ─────────────────────────────────────────────────
def draw_difficulty(surface: pygame.Surface, sel: int,
                    high_scores: dict[str,int], tick: int) -> None:
    from src.core.asset_manager import AssetManager
    am = AssetManager.instance()
    _overlay(surface, 180)
    cx = SCREEN_WIDTH // 2
    _text(surface, am.font_large, "SELECT  DIFFICULTY", C_TEXT, cx, 85)

    card_w, card_h = 130, 112
    total = len(DIFF_KEYS) * card_w + (len(DIFF_KEYS) - 1) * 12
    sx    = cx - total // 2
    cy    = 148

    for i, key in enumerate(DIFF_KEYS):
        d    = DIFFICULTIES[key]
        col  = d["color"]
        x    = sx + i * (card_w + 12)
        rect = pygame.Rect(x, cy, card_w, card_h)
        selected = (i == sel)

        bg = pygame.Surface(rect.size, pygame.SRCALPHA)
        bg.fill((*C_UI_BG, 230 if selected else 85))
        surface.blit(bg, rect.topleft)

        bw = 3 if selected else 1
        bc = col if selected else C_BORDER
        pygame.draw.rect(surface, bc, rect, bw, border_radius=10)

        if selected:
            p = 2 + int(2 * abs(math.sin(tick * 0.08)))
            pygame.draw.rect(surface, (*col, 75),
                             rect.inflate(p*2, p*2), 2, border_radius=12)

        _text(surface, am.font_medium, d["label_en"],    col if selected else C_DIM, x+card_w//2, cy+24)
        _text(surface, am.font_thai,   d["label"],       col if selected else C_DIM, x+card_w//2, cy+54)
        _text(surface, am.font_small,  f"Best:{high_scores.get(key,0)}", C_BEST if selected else C_DIM,
              x+card_w//2, cy+84)
        if selected:
            _text(surface, am.font_medium, "▲", col, x+card_w//2, cy+card_h+10)

    # Obstacle legend
    ly = cy + card_h + 48
    from src.core.asset_manager import AssetManager as AM2
    am2 = AM2.instance()
    items = [(am2.rock,"Rock=DEADLY"), (am2.bush,"Bush=DEADLY"), (am2.log,"Log=passable")]
    lx = cx - 210
    for img, lbl in items:
        surface.blit(pygame.transform.scale(img,(22,22)), (lx, ly))
        surface.blit(am.font_small.render(lbl, True, C_DIM), (lx+26, ly+2))
        lx += 148
    _text(surface, am.font_small,
          "◄ ► choose   SPACE start   ESC back", C_DIM, cx, ly+34)


# ── Pause ──────────────────────────────────────────────────────────────
def draw_pause(surface: pygame.Surface) -> None:
    from src.core.asset_manager import AssetManager
    am = AssetManager.instance()
    _overlay(surface, 130)
    cx, cy = SCREEN_WIDTH//2, SCREEN_HEIGHT//2
    _text(surface, am.font_huge,  "PAUSED",              C_TEXT, cx, cy-28)
    _text(surface, am.font_small, "P=Resume   Q=Quit",   C_DIM,  cx, cy+40)


# ── Game Over ──────────────────────────────────────────────────────────
def draw_game_over(surface: pygame.Surface, score: int, best: int,
                   diff_key: str, new_record: bool) -> None:
    from src.core.asset_manager import AssetManager
    am   = AssetManager.instance()
    dcol = DIFFICULTIES[diff_key]["color"]
    _overlay(surface, 182)
    cx, cy = SCREEN_WIDTH//2, SCREEN_HEIGHT//2

    _text(surface, am.font_huge, "GAME  OVER", C_DANGER, cx, cy-145)

    box = pygame.Rect(cx-230, cy-92, 460, 175)
    _box(surface, box, alpha=225)
    _text(surface, am.font_medium, DIFFICULTIES[diff_key]["label_en"], dcol,  cx, cy-66)
    _text(surface, am.font_large,  f"Score : {score}",                 C_SCORE, cx, cy-28)
    _text(surface, am.font_large,  f"Best  : {best}",                  C_BEST,  cx, cy+18)
    if new_record:
        _text(surface, am.font_medium, "🏆  NEW RECORD!", C_NEW_REC, cx, cy+60)

    _text(surface, am.font_medium, "SPACE = Change difficulty", C_TEXT,    cx, cy+106)
    _text(surface, am.font_small,  "R = Play again   Q = Quit", C_DIM,     cx, cy+136)
