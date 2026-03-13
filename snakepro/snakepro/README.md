# 🐍 Snake Pro — OOP / SOLID / Design Patterns Edition

> พัฒนาด้วย Python + Pygame ตามหลักการ OOP, SOLID และ Design Patterns

---

## 👥 ทีมพัฒนา

| ชื่อ |รหัสนักศึกษา |
|------|-------|
| กฤชณัท ศิริรังสรรค์กุล | 68114540023 |

---

## 📁 โครงสร้างโฟลเดอร์

```
snakepro/
├── main.py                      ← Entry point
├── pyproject.toml               ← Project metadata & build config
├── requirements.txt             ← Runtime dependencies
├── generate_assets.py           ← สร้าง pixel-art assets (PIL)
├── highscores.json              ← บันทึกอัตโนมัติ
├── README.md
├── .vscode/
│   ├── launch.json              ← F5 = รันเกม, Shift+F5 = pytest
│   └── settings.json
│
├── assets/
│   └── images/                  ← grass, snake_*, apple, golden_apple,
│                                    rock, bush, log, overlay
│
├── config/
│   └── settings.py              ← ค่าคงที่ทั้งหมด (Single Source of Truth)
│
├── src/
│   ├── core/
│   │   ├── asset_manager.py     ← Singleton + Flyweight
│   │   ├── game.py              ← State Context + Facade
│   │   ├── score_system.py      ← Observer subscriber + JSON persistence
│   │   └── states.py            ← State Pattern (Start/Diff/Playing/Pause/GameOver)
│   │
│   ├── entities/
│   │   ├── base.py              ← Abstract base classes (ISP, DIP)
│   │   ├── food.py              ← NormalFood, GoldenFood (Inheritance + Template Method)
│   │   ├── obstacle.py          ← Rock, Bush, Log (Polymorphism, LSP)
│   │   └── snake.py             ← Snake entity (Encapsulation, Composition)
│   │
│   ├── systems/
│   │   ├── food_system.py       ← Food lifecycle + Observer publisher
│   │   └── world_system.py      ← Grass + obstacle placement (Factory)
│   │
│   ├── ui/
│   │   └── hud.py               ← Pure rendering helpers (SRP)
│   │
│   └── patterns/
│       ├── observer.py          ← EventBus + IEventSubscriber
│       ├── factory.py           ← FoodFactory, ObstacleFactory
│       └── state.py             ← AbstractGameState
│
└── tests/
    └── test_snake.py            ← Unit tests (pytest)
```

---

## 🚀 วิธีติดตั้งและรัน

### 1. แตกไฟล์ / เปิดใน VS Code
```powershell
cd snakepro
code .
```

### 2. สร้าง Virtual Environment
```powershell
py -3.12 -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux
```

### 3. ติดตั้ง dependencies
```powershell
pip install -r requirements.txt
# หรือ
pip install pygame
```

### 4. สร้าง assets (ครั้งแรก)
```powershell
py -3.12 generate_assets.py
```

### 5. รันเกม
```powershell
py -3.12 main.py
```
หรือกด **F5** ใน VS Code

### 6. รัน Unit Tests
```powershell
py -3.12 -m pytest -v
```

---

## 🎮 การควบคุม

| ปุ่ม | การทำงาน |
|------|---------|
| Arrow / WASD | เคลื่อนที่งู |
| Space | เริ่ม / เลือก / Restart |
| P | Pause / Resume |
| R | เล่นซ้ำระดับเดิม |
| ESC | ย้อนกลับ |
| Q | ออกจากเกม |

---

## 🍎 ระบบอาหาร

| อาหาร | คะแนน | หมายเหตุ |
|-------|-------|---------|
| 🍎 แอปเปิลแดง | +10 | ปรากฏตลอดเวลา |
| 🌟 แอปเปิลทอง | +50 | สุ่มโอกาส 12%, หายไปใน 300 ticks |

---

## ⚔️ อุปสรรค

| ประเภท | ผล | เพิ่มขึ้นตามระดับ |
|--------|-----|-----------------|
| 🪨 Rock (หิน) | ตายทันที | ✓ |
| 🌿 Bush (พุ่มไม้) | ตายทันที | ✓ |
| 🪵 Log (ท่อนไม้) | เลื้อยผ่านได้ | ✓ |

---

## 📊 ระดับความยาก

| ระดับ | ความเร็วเริ่ม | อุปสรรค |
|-------|-------------|---------|
| ง่ายมาก | 6 fps | 0 |
| ง่าย | 8 fps | 8 |
| ปานกลาง | 10 fps | 16 |
| ยาก | 14 fps | 26 |
| ยากมาก | 18 fps | 38 |

---

## 🏗️ หลักการที่ใช้

### OOP
| หลักการ | ไฟล์ |
|---------|------|
| **Inheritance** | `NormalFood`, `GoldenFood` extends `AbstractFood` |
| **Polymorphism** | `RockObstacle`, `BushObstacle`, `LogObstacle` — `draw()` ต่างกัน |
| **Encapsulation** | `Snake._body` private, เข้าถึงผ่าน property เท่านั้น |
| **Abstraction** | `AbstractFood`, `AbstractObstacle`, `AbstractGameState` |
| **Composition** | `Game` owns `Snake`, `WorldSystem`, `FoodSystem`, `ScoreSystem` |

### SOLID
| หลักการ | ตัวอย่าง |
|---------|---------|
| **SRP** | `ScoreSystem` คะแนนอย่างเดียว, `WorldSystem` map อย่างเดียว |
| **OCP** | เพิ่ม obstacle ใหม่ด้วย subclass, ไม่ต้องแก้ Factory |
| **LSP** | obstacle ทุกตัวแทน `AbstractObstacle` ได้ |
| **ISP** | `Drawable`, `Updatable`, `Collidable` แยกกัน |
| **DIP** | `Game` depend on `AbstractGameState` ไม่ใช่ concrete state |

### Design Patterns
| Pattern | ไฟล์ |
|---------|------|
| **State** | `patterns/state.py`, `core/states.py` |
| **Observer** | `patterns/observer.py`, `core/score_system.py` |
| **Factory Method** | `patterns/factory.py` |
| **Singleton** | `core/asset_manager.py` (AssetManager), `patterns/observer.py` (EventBus) |
| **Template Method** | `entities/base.py` AbstractFood.draw() |
| **Facade** | `core/game.py` Game class |
| **Flyweight** | `core/asset_manager.py` grass_background cache |
