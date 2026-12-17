from core.config import config
from support.support import dots

def i_call_you_the_gatherer():
    config["gatherer_genie"] += 1

    print("You have summoned a Gatherer Genie.")
    print()

def arise_my_builder():
    config["builder_genie"] += 1

    print("You have summoned a Builder Genie.")
    print()

def the_sands_of_time():
    config["sand"] += 3

    print("You gain 3 sand.")
    print()

def the_mountains_bounty():
    config["stone"] += 3

    print("You gain 3 stone.")
    print()

def the_sacred_reservoir():
    config["water"] += 3

    print("You gain 3 water.")
    print()

def jackpot():
    config["sand"] += 5
    config["stone"] += 5
    config["water"] += 5

    print("You gain 5 sand, 5 stone, and 5 water.")
    print()

def arcane_transmutation():
    if (config["gatherer_genie"] == 0 and config["builder_genie"] == 0):
        print("You don't have genies.")
        print("Returning card to your hand", end="")
        dots()
        config["cards"].append("arcane_transmutation")
        print()
    else :
        while True:
            print("Which genie do you want to swap?")
            print("1. Gatherer")
            print("2. Builder")
            print()

            while True:
                raw_choice = input("Your choice: ")
                print()
        
                try:
                    parsed = int(raw_choice)
                    
                except ValueError:
                    print("Your choice is invalid!\n")
                    continue

                if (parsed != 1 and parsed != 2):
                    print("Your choice is invalid!\n")
                    continue

                break
                
            if (parsed == 1):
                if (config["gatherer_genie"] == 0) :
                    print("You don't have Gatherer Genie.")
                else :
                    config["gatherer_genie"] -= 1
                    config["builder_genie"] += 1
                    break
            else:
                if (config["builder_genie"] == 0) :
                    print("You don't have Builder Genie.")
                else :
                    config["builder_genie"] -= 1
                    config["gatherer_genie"] += 1
                    break

        print("Transmutating", end="")
        dots()
        print("Transmutation successful.")
        print()

def be_patient_darling():
    config["skip_roro"] = 1
    print("Roro successfully charmed. She loses her next turn.")
    print()

def i_will_gather_for_you_my_lord():
    if (config["sand"] < 5 or config["stone"] < 5 or config["water"] < 5) :
        print("You don't have enough materials.")
        print("Returning card to your hand", end="")
        dots()
        config["cards"].append("i_will_gather_for_you_my_lord")
        print()
    elif (config["gatherer_genie"] == 0):
        print("You don't have Gatherer genies.")
        print("Returning card to your hand", end="")
        dots()
        config["cards"].append("i_will_gather_for_you_my_lord")
        print()
    else :
        config["sand"] -= 5
        config["stone"] -= 5
        config["water"] -= 5
        config["gatherer_genie"] -= 1
        config["up_gatherer_genie"] += 1
        print("Your genie feels motivated.")
        print(f"You now have {config["gatherer_genie"]} Gatherer Genie and {config["up_gatherer_genie"]} upgraded Gatherer Genie.")
        print()
        print(f"Upgraded Gatherer Genie will gather 3 to 6 materials per turn.")
        print()

def my_life_is_to_build_for_you_my_lord():
    if (config["sand"] < 5 or config["stone"] < 5 or config["water"] < 5) :
        print("You don't have enough materials.")
        print("Returning card to your hand", end="")
        dots()
        config["cards"].append("my_life_is_to_build_for_you_my_lord")
        print()
    elif (config["builder_genie"] == 0):
        print("You don't have builder genies.")
        print("Returning card to your hand", end="")
        dots()
        config["cards"].append("my_life_is_to_build_for_you_my_lord")
        print()
    else :
        config["sand"] -= 5
        config["stone"] -= 5
        config["water"] -= 5
        config["builder_genie"] -= 1
        config["up_builder_genie"] += 1
        print("Your genie feels motivated.")
        print(f"You now have {config["builder_genie"]} Builder Genie and {config["up_builder_genie"]} upgraded Builder Genie.")
        print()
        print(f"Upgraded Builder Genie will make 2 templess per turn.")
        print()