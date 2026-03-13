"""
main.py — Snake Pro Entry Point
════════════════════════════════
Run:  py -3.12 main.py
      or press F5 in VS Code
"""
from src.core.game import Game


def main() -> None:
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
