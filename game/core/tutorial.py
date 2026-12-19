# Imports
import random
import time

from core.config import config
from cards.cards import CARDS
from roro.roro import RORO
from bonus.bonus import BONUS_POS, BONUS_NEG
from core.gathering_phase import gathering_phase
from core.building_phase import building_phase
from support.support import dots

CARD_EFFECT_ART = {
    "i_call_you_the_gatherer": ("  o", " /|\\", " / \\"),
    "arise_my_builder": (" [#]", " /|\\", " / \\"),
    "the_sands_of_time": (" .'.", " / \\", "/___\\"),
    "the_mountains_bounty": (" .--.", "(####)", " `--'"),
    "the_sacred_reservoir": ("  __ ", " /  \\", "|~~~~|"),
    "jackpot": (" .'.  .--.  __ ", " / \\ (####) /  \\", "/___\\ `--' |~~~~|"),
    "arcane_transmutation": ("Gatherer  <->  Builder",),
    "be_patient_darling": ("  .-.", " (   )", "  `-'"),
    "i_will_gather_for_you_my_lord": ("  o  ->  O", " /|\\    /|\\", " / \\    / \\"),
    "my_life_is_to_build_for_you_my_lord": (" [#] -> [##]", " /|\\    /|\\", " / \\    / \\"),
}

RORO_EFFECT_ART = {
    "go_away": ("  o  ->  .", " /|\\", " / \\"),
    "down_with_the_earth": ("  /\\", " /  \\", "/_xx_\\"),
    "a_quiet_night": ("  .  *", "   __", "  (__)"),
    "a_moment_of_darkness": ("  .-.", " ( x )", "  `-'"),
    "theft_of_fortune": ("[S] [R] [W]  ->  [ ]",),
    "the_roosters_cry": ("  ,~.", " (o )>", " /|\\"),
}

RESOURCE_ART = {
    "sand": ("  /\\", " /  \\", "/____\\"),
    "stone": (" .--.", "(####)", " `--'"),
    "water": ("  __ ", " /  \\", "|~~~~|"),
}

TEMPLE_ART = ("  /\\", " /  \\", "|____|")


def print_ascii_art(art):
    print()
    for line in art:
        print(line)
    print()


def _print_card_pick_art(card_name):
    width = max(len(card_name) + 4, 22)
    border = "+" + "-" * width + "+"
    print()
    print(border)
    print("|" + "*" + " " * (width - 2) + "*" + "|")
    print("|" + card_name.center(width) + "|")
    print("|" + "*" + " " * (width - 2) + "*" + "|")
    print(border)
    print()


def _print_counted_art(label, count, art):
    if count == 0:
        return

    print()
    print(f"{label} ({count}):")
    icons_per_row = 8
    for start in range(0, count, icons_per_row):
        row_count = min(icons_per_row, count - start)
        for line in art:
            print(" ".join(line for _ in range(row_count)))
    print()


def _print_gathered_materials(sand, stone, water):
    for material, amount in (("Sand", sand), ("Stone", stone), ("Water", water)):
        _print_counted_art(material, amount, RESOURCE_ART[material.lower()])


if __name__ == "__main__":

    config.update({
        "turn": 0,
        "max_turn": 2,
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
        "cards_given": 2,
        "cards_max": 10,
        "divine_acceleration_turns": 0,
        "rooster_cry_start": 0.00005,
        "disable_rooster_cry": False,
    })

    print("You are Bandung Bondowoso, trying to build 100 temples before Roro decides that it is morning.")
    print("Your goal is to build 100 temples before the turn limit.")
    print()
    while True:
        raw_choice = input('Type "next" to continue: ').strip().lower()
        print()
        if (raw_choice == "next"):
            break
        print("Your choice is invalid!\n")

    while True:

        # Turns
        if (config["turn"] == 0):
            print("Time to build!")
            print()
        else:
            print("Next turn!")
            print()
        time.sleep(0.5)
        config["turn"] += 1
        print(f"===== TURN {config["turn"]} ====")
        print(f'Up to {config["max_turn"] - config["turn"]} turn(s) left until Roro decided that it is morning.')
        time.sleep(0.5)
        print()
        print(f"Your temple: {config["temple"]}")
        print(f"{100 - config["temple"]} temple(s) to go!")
        print()
        time.sleep(1)

        if (config["turn"] == config["max_turn"] - 10):
            print("Roro's getting impatient", end="")
            dots()
            print()
            time.sleep(1)
        elif (config["turn"] == config["max_turn"]):
            print("This is your last chance. Roro is watching you", end="")
            dots()
            print()
            time.sleep(1)

        # Bonus time
        if (config["turn"] % 3 == 0):
            print(f"----- DIVINE INTERUPTION -----")
            time.sleep(1)

            reroll_costs = 3

            while True:
                # Positive
                bonus_pos_key = random.choice(list(BONUS_POS.keys()))
                bonus_pos = BONUS_POS[bonus_pos_key]

                # Negative
                bonus_neg_key = random.choice(list(BONUS_NEG.keys()))
                bonus_neg = BONUS_NEG[bonus_neg_key]

                print(f"=== {bonus_pos["name"]} ===")
                print(f"{bonus_pos["description"]}")
                print()
                print(f"=== {bonus_neg["name"]} ===")
                print(f"{bonus_neg["description"]}")
                print()

                time.sleep(2)

                if (config["sand"] >= reroll_costs and config["stone"] >= reroll_costs and config["water"] >= reroll_costs) :
                    print("(1) Take it")
                    print(f"(2) Reroll for {reroll_costs} of each your materials")
                    print()

                    print(f"Sand: {config['sand']}")
                    print(f"Stone: {config['stone']}")
                    print(f"Water: {config['water']}")
                    print()

                    raw_choice = input("Your choice: ").strip().lower()
                    print()

                    try:
                        parsed = int(raw_choice)
                    except ValueError:
                        print("Your choice is invalid!\n")
                        continue

                    if (parsed < 1 or parsed > 2):
                        print("Your choice is invalid!\n")
                        continue

                    if (parsed == 1) :
                        print("You are brave.")
                        print()
                        bonus_pos["effect"]()
                        bonus_neg["effect"]()
                        time.sleep(1)
                        break
                    else:
                        config["sand"] -= reroll_costs
                        config["stone"] -= reroll_costs
                        config["water"] -= reroll_costs
                        reroll_costs += 1
                        continue
                else:
                    print("You don't have the materials to bargain, so you must accept it.")
                    print()
                    time.sleep(2)
                    bonus_pos["effect"]()
                    bonus_neg["effect"]()
                    time.sleep(2)
                    break

        # Card collecting
        if (config["turn"] % 10 == 0):
            print("Time to pick up the pace!")
            print()
            config["cards_given"] += 1

        for i in range(config["cards_given"]):
            keys = []
            weights = []

            for key, card in CARDS.items():
                keys.append(key)
                weights.append(float(card["rarity"]))

            chosen_card = random.choices(keys, weights=weights, k=1)[0]
            config["cards"].append(chosen_card)

        if (len(config["cards"]) > config["cards_max"]):
            print("Your hand is full.")
            print()
            time.sleep(0.5)

            while (len(config["cards"]) > config["cards_max"]):
                print("Pick the number of the card you want to discard:")
                for i, card_key in enumerate(config["cards"], start=1):
                    card_name = CARDS[card_key]["name"]
                    print(f"({i})\t {card_name}")
                print()
                time.sleep(0.5)

                while True:
                    raw_choice = input("Your choice: ").strip().lower()
                    print()

                    try:
                        parsed = int(raw_choice)
                    except ValueError:
                        print("Your choice is invalid!\n")
                        continue

                    if parsed < 1 or parsed > len(config["cards"]):
                        print("Your choice is invalid!\n")
                        continue

                    choice = parsed
                    break

                print(f"You removed {CARDS[config["cards"][choice - 1]]["name"]}.")
                print()
                time.sleep(1)
                config["cards"].pop(choice - 1)

        # Your turn
        print(f"----- YOUR TURN -----")
        time.sleep(1)

        if (config["turn"] == 2):
            print("Pick a card to play. The game will continue as usual through your second turn.")
            print()

        tutorial_step = 0
        while True:
            if (config["skip_bandung"] > 0):
                config["skip_bandung"] -= 1
                print("Your turn is skipped.")
                print()
                time.sleep(1)
                break

            skip = False
            choice = None

            def list_turn_cards():
                print("Pick the number of the card you want to play:")
                for i, card_key in enumerate(config["cards"], start=1):
                    card_name = CARDS[card_key]["name"]
                    print(f"({i})\t {card_name}")
                print("(skip)\t Finish turn early.")
                print("(stats)\t Check your status.")
                print("(help)\t Look at your cards' description.")
                print()
                time.sleep(0.5)

            list_turn_cards()

            while True:
                if (config["turn"] == 1 and tutorial_step == 0):
                    print("Your turn is when you choose a card to play. You can also check your cards, view your stats, or skip.")
                    raw_choice = input('Type "next" to continue: ').strip().lower()
                    print()
                    if (raw_choice != "next"):
                        print("Your choice is invalid!\n")
                        continue
                    tutorial_step += 1
                    list_turn_cards()
                    continue
                elif (config["turn"] == 1 and tutorial_step == 1):
                    print("The help command shows each card's name and what it does.")
                    raw_choice = input('Type "help": ').strip().lower()
                    if (raw_choice != "help"):
                        print("Your choice is invalid!\n")
                        continue
                    tutorial_step += 1
                elif (config["turn"] == 1 and tutorial_step == 2):
                    print("The stats command shows your temple, Genies, and resources.")
                    raw_choice = input('Type "stats": ').strip().lower()
                    if (raw_choice != "stats"):
                        print("Your choice is invalid!\n")
                        continue
                    tutorial_step += 1
                elif (config["turn"] == 1 and tutorial_step == 3):
                    print("The skip command ends your turn without playing a card.")
                    raw_choice = input('Type "skip": ').strip().lower()
                    if (raw_choice != "skip"):
                        print("Your choice is invalid!\n")
                        continue
                    tutorial_step += 1
                else:
                    raw_choice = input("Your choice: ").strip().lower()
                print()

                if raw_choice == "skip":
                    skip = True
                    break

                if raw_choice == "stats":
                    print("====================")
                    print(f"Temple: {config['temple']}")
                    print()
                    print(f"Gatherer Genie: {config['gatherer_genie']}")
                    if (config['up_gatherer_genie'] > 0) : print(f"Upraded Gatherer Genie: {config['up_gatherer_genie']}")
                    print(f"Builder Genie: {config['builder_genie']}")
                    if (config['up_builder_genie'] > 0) : print(f"Upraded Builder Genie: {config['up_builder_genie']}")
                    print()
                    print(f"Sand: {config['sand']}")
                    print(f"Stone: {config['stone']}")
                    print(f"Water: {config['water']}")
                    if (config['divine_acceleration_turns'] > 0) : print(); print(f"Divine acceleration turns left: {config['divine_acceleration_turns']}")
                    print("====================")
                    print()
                    time.sleep(2)
                    list_turn_cards()
                    continue

                if raw_choice == "help":
                    print("====================")
                    for i in range(len(config["cards"])):
                        card = CARDS[config["cards"][i]]
                        print(card["name"])
                        print(card["description"])
                        if (i < len(config["cards"]) - 1):
                            print()
                    print("====================")
                    print()
                    time.sleep(2)
                    list_turn_cards()
                    continue

                try:
                    parsed = int(raw_choice)
                except ValueError:
                    print("Your choice is invalid!\n")
                    continue

                if parsed < 1 or parsed > len(config["cards"]):
                    print("Your choice is invalid!\n")
                    continue

                choice = parsed
                break

            if (skip):
                print("You finished your turn early.")
                print()
                time.sleep(1)
                break

            card_action = config["cards"].pop(choice - 1)
            _print_card_pick_art(CARDS[card_action]["name"])
            print("Casting spells", end="")
            dots()
            print_ascii_art(CARD_EFFECT_ART[card_action])
            CARDS[card_action]["effect"]()
            time.sleep(1)

            if (len(config["cards"]) == 0 or CARDS[card_action]["end_turn"]):
                print("You finished your turn.")
                time.sleep(1)
                print()
                break

        print(f"----- GATHERING PHASE -----")
        time.sleep(1)
        sand_before = config["sand"]
        stone_before = config["stone"]
        water_before = config["water"]
        if (config["turn"] == 1):
            print("During the Gathering Phase, your Gatherer Genies collect materials for building.")
            while True:
                raw_choice = input('Type "next" to continue: ').strip().lower()
                print()
                if (raw_choice == "next"):
                    break
                print("Your choice is invalid!\n")
        gathering_phase()
        _print_gathered_materials(
            config["sand"] - sand_before,
            config["stone"] - stone_before,
            config["water"] - water_before,
        )
        time.sleep(1)

        print(f"----- BUILDING PHASE -----")
        time.sleep(1)
        temples_before = config["temple"]
        if (config["turn"] == 1):
            print("During the Building Phase, your Builder Genies spend materials to build temples.")
            while True:
                raw_choice = input('Type "next" to continue: ').strip().lower()
                print()
                if (raw_choice == "next"):
                    break
                print("Your choice is invalid!\n")
        building_phase()
        _print_counted_art("Temples built", config["temple"] - temples_before, TEMPLE_ART)
        time.sleep(1)

        # End the tutorial without showing a game ending
        if (config["temple"] == 100):
            break

        # Roro's turn
        print(f"----- RORO'S TURN -----")
        time.sleep(1)
        if (config["turn"] == 1):
            print("During Roro's turn, she can disrupt your progress or take a quiet night.")
            while True:
                raw_choice = input('Type "next" to continue: ').strip().lower()
                print()
                if (raw_choice == "next"):
                    break
                print("Your choice is invalid!\n")
        if (config["skip_roro"] > 0):
            config["skip_roro"] -= 1
            print("Roro's turn is skipped.")
            print()
            time.sleep(1)
        # Stop after the last tutorial turn without showing a game ending
        elif (config["turn"] + 1 > config["max_turn"]) :
            break
        else :
            print("Roro's turn.")
            while True: 
                actions = list(RORO.keys())
                weights = [(action["rarity"]) for action in RORO.values()]
                chosen_action = random.choices(actions, weights=weights, k=1)[0]
                roro_action = RORO[chosen_action]

                print(f"Roro chose {roro_action['name']}.")
                print_ascii_art(("  .-.", " (o o)", "  |=|", " /___\\"))
                print("Roro's doing something", end="")
                dots()
                print_ascii_art(RORO_EFFECT_ART[chosen_action])
                roro_action["effect"]()
                time.sleep(1)

                if (roro_action["end_turn"]):
                    time.sleep(2)
                    break

        if (config["turn"] == 2):
            break

        # Bonuses
        if (config["divine_acceleration_turns"] > 0) :
            config["divine_acceleration_turns"] -= 1   

    print("You have learned everything. Returning to the main menu.")
    print()

