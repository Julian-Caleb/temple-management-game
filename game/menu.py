# Imports
import subprocess
import sys
from pathlib import Path

from core.config import config

DIFFICULTIES = {
    "easy": {
        "max_turn": 50,
        "cards_given": 4,
        "rooster_cry_start": 0,
        "disable_rooster_cry": True,
    },
    "medium": {
        "max_turn": 40,
        "cards_given": 3,
        "rooster_cry_start": 0.00005,
        "disable_rooster_cry": False,
    },
    "hard": {
        "max_turn": 30,
        "cards_given": 2,
        "rooster_cry_start": 0.0001,
        "disable_rooster_cry": False,
    },
}


def main():
    while True:
        print("===== TEMPLE MANAGEMENT =====")
        print("(1)\tPlay")
        print("(2)\tTutorial")
        print("(3)\tExit")
        print()
        choice = input("Your choice: ").strip().lower()
        print()

        if (choice in ("1", "play")):
            while True:
                print("Choose a difficulty:")
                print("(1) Easy")
                print("(2) Medium")
                print("(3) Hard")
                print()
                difficulty = input("Your choice: ").strip().lower()
                print()

                difficulty_names = {
                    "1": "easy",
                    "2": "medium",
                    "3": "hard",
                }
                difficulty = difficulty_names.get(difficulty, difficulty)
                if (difficulty not in DIFFICULTIES):
                    print("Your choice is invalid!\n")
                    continue

                settings = DIFFICULTIES[difficulty]
                config.update({
                    "turn": 0,
                    "max_turn": settings["max_turn"],
                    "sand": 0,
                    "stone": 0,
                    "water": 0,
                    "temple": 0,
                    "gatherer_genie": 0,
                    "up_gatherer_genie": 0,
                    "builder_genie": 0,
                    "up_builder_genie": 0,
                    "skip_bandung": 0,
                    "skip_roro": 0,
                    "cards": [],
                    "cards_given": settings["cards_given"],
                    "cards_max": 10,
                    "divine_acceleration_turns": 0,
                    "rooster_cry_start": settings["rooster_cry_start"],
                    "disable_rooster_cry": settings["disable_rooster_cry"],
                })
                subprocess.run(
                    [sys.executable, "-m", "core.main"],
                    check=True,
                    cwd=Path(__file__).resolve().parent,
                )
                break
        elif (choice in ("2", "tutorial")):
            subprocess.run(
                [sys.executable, "-m", "core.tutorial"],
                check=True,
                cwd=Path(__file__).resolve().parent,
            )
        elif (choice in ("3", "exit")):
            print("Goodbye!")
            return
        else :
            print("Your choice is invalid!\n")


if __name__ == "__main__":
    main()
