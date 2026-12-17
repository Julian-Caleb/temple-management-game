import random
from core.config import config
from support.support import dots
import time

def gathering_phase():
    if (config["gatherer_genie"] == 0):
        print("You don't have Gatherer Genie!")
        print("Skipping gathering phase", end="")
        dots()
    else:
        print("Gathering phase", end="")
        dots()

        sand_gathered = 0
        stone_gathered = 0
        water_gathered = 0
        
        multiplier = 2 if (config["divine_acceleration_turns"] > 0) else 1

        for i in range(config["gatherer_genie"]):
            sand_gathered += random.randint(1, 5) * multiplier
            stone_gathered += random.randint(1, 5) * multiplier
            water_gathered += random.randint(1, 5) * multiplier

        for i in range(config["up_gatherer_genie"]):
            sand_gathered += random.randint(3, 6) * multiplier
            stone_gathered += random.randint(3, 6) * multiplier
            water_gathered += random.randint(3, 6) * multiplier

        print(f"Your genies find {sand_gathered} sand, {stone_gathered} stone, and {water_gathered} water.")

        config["sand"] += sand_gathered
        config["stone"] += stone_gathered
        config["water"] += water_gathered       

    print()
