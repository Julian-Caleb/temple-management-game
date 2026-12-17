import random
from core.config import config
from support.support import dots
import time

def building_phase():
    if (config["builder_genie"] == 0):
        print("You don't have Builder Genie!")
        print("Skipping building phase", end="")
        dots()
    else:
        print("Building phase", end="")
        dots()

        temple_built = 0

        multiplier = 2 if (config["divine_acceleration_turns"] > 0) else 1

        for i in range(config["builder_genie"]):
            sand_needed = random.randint(1, 3)
            stone_needed = random.randint(1, 3)
            water_needed = random.randint(1, 3)

            if (config["sand"] < sand_needed or config["stone"] < stone_needed or config["water"] < water_needed) :
                print("You don't have enough resources to continue!")
                break
            else :
                temple_built += (1 * multiplier)
                config["sand"] -= sand_needed
                config["stone"] -= stone_needed
                config["water"] -= water_needed  

        if (config["up_builder_genie"] > 0):
            for i in range(2 * config["up_builder_genie"]):
                sand_needed = random.randint(1, 3)
                stone_needed = random.randint(1, 3)
                water_needed = random.randint(1, 3)

                if (config["sand"] < sand_needed or config["stone"] < stone_needed or config["water"] < water_needed) :
                    print("You don't have enough resources to continue!")
                    break
                else :
                    temple_built += (1 * multiplier)
                    config["sand"] -= sand_needed
                    config["stone"] -= stone_needed
                    config["water"] -= water_needed  

        config["temple"] += temple_built

        if (temple_built < 2) :
            print(f"Your genies have built {temple_built} temple.")
        else :
            print(f"Your genies have built {temple_built} temples.")

    print()
