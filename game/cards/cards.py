from cards import cards_actions

CARDS = {
    "i_call_you_the_gatherer": {
        "name": "I call you! The Gatherer!",
        "description": "Summon a Gatherer Genie. At the start of each turn, it collects 1-5 units of sand, stone, and water independently.",
        "rarity": "0.8",
        "effect": cards_actions.i_call_you_the_gatherer,
        "end_turn": False,
    },
    "arise_my_builder": {
        "name": "Arise! My Builder!",
        "description": "Summon a Builder Genie. At the start of each turn, it attempts to build one temple, spending 1-3 units of each resource independently. It cannot build if resources are insufficient.",
        "rarity": "0.8",
        "effect": cards_actions.arise_my_builder,
        "end_turn": False,
    },
    "the_sands_of_time": {
        "name": "The Sands of Time",
        "description": "Gain 3 sand.",
        "rarity": "0.5",
        "effect": cards_actions.the_sands_of_time,
        "end_turn": False,
    },
    "the_mountains_bounty": {
        "name": "The Mountain's Bounty",
        "description": "Gain 3 stone.",
        "rarity": "0.5",
        "effect": cards_actions.the_mountains_bounty,
        "end_turn": False,
    },
    "the_sacred_reservoir": {
        "name": "The Sacred Reservoir",
        "description": "Gain 3 water.",
        "rarity": "0.5",
        "effect": cards_actions.the_sacred_reservoir,
        "end_turn": False,
    },
    "jackpot": {
        "name": "Jackpot!",
        "description": "Gain 5 sand, 5 stone, and 5 water. Playing this card ends your turn.",
        "rarity": "0.3",
        "effect": cards_actions.jackpot,
        "end_turn": True,
    },
    "arcane_transmutation": {
        "name": "Arcane Transmutation",
        "description": "Swap the roles of two selected Genies: Gatherer becomes Builder, and Builder becomes Gatherer. Cannot be used on upgraded Genie.",
        "rarity": "0.5",
        "effect": cards_actions.arcane_transmutation,
        "end_turn": False,
    },
    "be_patient_darling": {
        "name": "Be Patient, Darling",
        "description": "Cast a spell that prevents Roro from taking her next turn. This will overwrite any similar spell or bonus. Playing this card ends your turn.",
        "rarity": "0.3",
        "effect": cards_actions.be_patient_darling,
        "end_turn": True,
    },
    "i_will_gather_for_you_my_lord" : {
        "name": "I will gather for you, my lord",
        "description": "Spend 5 sand, 5 stone, and 5 water to upgrade one Gatherer Genie. It now collects 3-6 units of each resource per turn. Playing this card ends your turn.",
        "rarity": "0.3",
        "effect": cards_actions.i_will_gather_for_you_my_lord,
        "end_turn": False,
    },
    "my_life_is_to_build_for_you_my_lord" : {
        "name": "My life is to build for you, my lord",
        "description": "Spend 5 sand, 5 stone, and 5 water to upgrade one Builder Genie. It now build 2 temples per turn. Each still need their own resources. Playing this card ends your turn.",
        "rarity": "0.3",
        "effect": cards_actions.my_life_is_to_build_for_you_my_lord,
        "end_turn": False,
    }
}
