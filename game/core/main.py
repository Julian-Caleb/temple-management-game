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

if __name__ == "__main__":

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
            print("Casting spells", end="")
            dots()
            CARDS[card_action]["effect"]()
            time.sleep(1)

            if (len(config["cards"]) == 0 or CARDS[card_action]["end_turn"]):
                print("You finished your turn.")
                time.sleep(1)
                print()
                break

        print(f"----- GATHERING PHASE -----")
        time.sleep(1)
        gathering_phase()
        time.sleep(1)

        print(f"----- BUILDING PHASE -----")
        time.sleep(1)
        building_phase()
        time.sleep(1)

        # Bondowoso's wins
        if (config["temple"] == 100):
            print("You successfully built 100 temples!")
            print()
            time.sleep(2.5)

            dots()
            print()
            time.sleep(2.5)

            print("So, does Roro finally accepted your love?")
            print()
            time.sleep(2.5)

            dots()
            print()
            time.sleep(2.5)

            print("That will be a story for another day.")
            print()
            time.sleep(3)

            print("===== YOU WIN =====")
            print()
            time.sleep(2)
            break

        # Roro's turn
        print(f"----- RORO'S TURN -----")
        time.sleep(1)
        if (config["skip_roro"] > 0):
            config["skip_roro"] -= 1
            print("Roro's turn is skipped.")
            print()
            time.sleep(1)
        # Roro's wins
        elif (config["turn"] + 1 > config["max_turn"]) :
            RORO["the_roosters_cry"]["effect"]()

            print("===== YOU LOSE =====")
            print()
            time.sleep(2)
            break
        else :
            print("Roro's turn.")
            while True: 
                actions = list(RORO.keys())
                weights = []
                for key in actions:
                    if (key == "the_roosters_cry"):
                        if (config["disable_rooster_cry"] or config["temple"] < 80):
                            weights.append(0)
                        else:
                            rooster_chance = config["rooster_cry_start"] * config["temple"] / 80
                            other_rarity = sum(
                                action["rarity"]
                                for action_key, action in RORO.items()
                                if action_key != "the_roosters_cry"
                            )
                            weights.append(
                                rooster_chance * other_rarity / (1 - rooster_chance)
                            )
                    else:
                        weights.append(RORO[key]["rarity"])
                chosen_action = random.choices(actions, weights=weights, k=1)[0]

                print("Roro's doing something", end="")
                dots()
                RORO[chosen_action]["effect"]()
                time.sleep(1)

                if (RORO[chosen_action]["end_turn"]):
                    time.sleep(2)
                    break

        # Bonuses
        if (config["divine_acceleration_turns"] > 0) :
            config["divine_acceleration_turns"] -= 1   

    print("THANK YOU FOR PLAYING!")
    print()
    exit

