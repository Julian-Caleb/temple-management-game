from core.config import config
from roro import roro_actions


RORO = {
    "go_away": {
        "name": "Go away!",
        "description": "Remove one Genie from Bandung's workforce. The probability doubles if Bandung has 5 or more Genies.",
        "rarity": 0.1 + 0.005 * int(config["temple"]),
        "effect": roro_actions.go_away,
        "end_turn": True,
    },
    "down_with_the_earth": {
        "name": "Down with the earth!",
        "description": "Destroy 1 of Bandung's temple, setting back his progress.",
        "rarity": 0.1 + 0.005 * int(config["temple"]),
        "effect": roro_actions.down_with_the_earth,
        "end_turn": True,
    },
    "a_quiet_night": {
        "name": "A quiet night",
        "description": "Roro takes no action this turn.",
        "rarity": 0.8 - 0.01 * int(config["temple"]),
        "effect": roro_actions.a_quiet_night,
        "end_turn": True,
    },
    "a_moment_of_darkness": {
        "name": "A moment of darkness",
        "description": "Stun Bandung, causing him to lose his next turn.",
        "rarity": 0.2,
        "effect": roro_actions.a_moment_of_darkness,
        "end_turn": True,
    },
    "theft_of_fortune": {
        "name": "Theft of fortune",
        "description": "Steal 1-2 units of each resource from Bandung. Resources cannot fall below zero.",
        "rarity": 0.2,
        "effect": roro_actions.theft_of_fortune,
        "end_turn": True,
    },
    "the_roosters_cry": {
        "name": "The Rooster's Cry",
        "description": "Steal 1-2 units of each resource from Bandung. Resources cannot fall below zero.",
        "rarity": 0,
        "effect": roro_actions.the_roosters_cry,
        "end_turn": True,
    }
}
