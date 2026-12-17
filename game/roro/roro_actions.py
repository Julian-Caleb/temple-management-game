from core.config import config
from support.support import dots
import random
import time

def go_away():
    available = []
    if config.get("gatherer_genie", 0) > 0:
        available.append("gatherer")
    if config.get("builder_genie", 0) > 0:
        available.append("builder")

    if not available:
        print("Roro tried to drive away a Genie, but Bandung has none left.")
        print()
        return

    chosen = random.choice(available)
    config[f"{chosen}_genie"] -= 1

    print(f"Roro drove away one of your {chosen.capitalize()} Genies.")
    print()

def down_with_the_earth():
    if (config["temple"] == 0): 
        print("Roro tried to destroy a temple, but Bandung has none.")
    else:
        config["temple"] -= 1

        print("Roro has destroyed one of your temples.")

    print()

def a_quiet_night():

    print("Roro decided to sit back and do nothing.")
    print()

def a_moment_of_darkness():

    config["skip_bandung"] = 1

    print("Bandung successfully charmed. He loses her next turn.")
    print()

def theft_of_fortune():

    if (config["sand"] == 0 and config["stone"] == 0 and config["water"] == 0):
        print("Roro tried to steal Bandung's material, but he has none.")
        print()
    else:
        config["sand"] -= random.randint(1, 2) if config["sand"] > 1 else 0
        config["stone"] -= random.randint(1, 2) if config["stone"] > 1 else 0
        config["water"] -= random.randint(1, 2) if config["water"] > 1 else 0

        print("Roro successfully steal some materials from Bandung.")
        print()

def the_roosters_cry():

    dots()
    print()

    time.sleep(2.5)

    print("Roro has decided that enough is enough.")
    print()

    time.sleep(2.5)

    print('"COCK-A-DOODLE-DOO!"')
    print()

    time.sleep(2.5)

    print("Roro forces the rooster to cry early, despite all the darkness of the sky.")
    print()

    time.sleep(2.5)

    print("You, the almighty Bandung Bondowoso, unleash all of your rage, and curse Roro Jonggrang into one of your temple.")
    print("Casting spells", end="")
    config["temple"] += 1
    dots()
    print()

    time.sleep(2.5)

    print("And there you are.")
    time.sleep(2)
    print(f"Standing there with your {config["temple"]} temples.")
    print()
    time.sleep(2.5)

    if (config["temple"] == 100) :
        print("Dedication so great, people know your story as the history of Prambanan.")
        print()