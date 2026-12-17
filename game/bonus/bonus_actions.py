from core.config import config
from support.support import dots

# Positive

def endless_workforce():
    print("Your love for her make yourself stronger", end="")
    dots()

    config["cards_max"] += 3

    print(f"Your maximum cards in hand is {config["cards_max"]}.")
    print()

def blessing_of_abundance():
    print("Your genies suddenly gain motivations", end="")
    dots()

    config["sand"] += 20
    config["stone"] += 20
    config["water"] += 20

    print("You instantly gain 20 sand, 20 stone, and 20 water.")
    print()

def divine_acceleration() :
    print("You suddenly gain revelation", end="")
    dots()

    config["divine_acceleration_turns"] = 5

    print("You now gain double the resources and build double the temples for the next 5 turns.")
    print()

# Negative

def the_great_sacrifice():
    print("Roro Jonggrang demands sacrifices", end="")
    dots()

    deleted_temple = (25 * config["temple"] // 100)
    config["temple"] = config["temple"] - deleted_temple

    print(f"{deleted_temple} of your temples are destroyed.")
    print()

def betrayal_of_the_genies():
    print("Some of your genies decided to backstab you", end="")
    dots()

    deleted_gatherer_genie = (config["gatherer_genie"] // 3)
    config["gatherer_genie"] = config["gatherer_genie"] - deleted_gatherer_genie
    deleted_builder_genie = (config["builder_genie"] // 3)
    config["builder_genie"] = config["builder_genie"] - deleted_builder_genie

    print(f"Removed {deleted_gatherer_genie} Gatherer Genie and {deleted_builder_genie} Builder Genie.")
    print()

def the_darkness_of_the_night():
    print("The dark brings chaos to your party", end="")
    dots()

    config["sand"] = 0
    config["stone"] = 0
    config["water"] = 0

    print("You lost all of your resources.")
    print()
