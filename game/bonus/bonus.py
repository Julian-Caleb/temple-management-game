from bonus import bonus_actions

BONUS_POS = {
    "endless_workforce": {
        "name": "Endless Workforce",
        "description": "Increase the maximum card capacity by 3 permanently.",
        "effect": bonus_actions.endless_workforce,
    },
    "blessing_of_abundance": {
        "name": "Blessing of Abundance",
        "description": "Instantly gain 20 units of sand, stone, and water.",
        "effect": bonus_actions.blessing_of_abundance,
    },
    "divine_acceleration": {
        "name": "Divine Acceleration",
        "description": "Double Gatherer production and Builder construction for the next 5 turns. Overwrite existing Divine Acceleration.",
        "effect": bonus_actions.divine_acceleration,
    },
    # "army_of_the_divine": {
    #     "name": "Army of the Divine",
    #     "description": "Instantly summon 3 Gatherer Genies and 3 Builder Genies.",
    #     "effect": bonus_actions.army_of_the_divine,
    # },
    # "miracle_of_creation": {
    #     "name": "Miracle of Creation",
    #     "description": "Instantly construct 10 temples without spending resources.",
    #     "effect": bonus_actions.miracle_of_creation,
    # },
}

BONUS_NEG = {
 "the_great_sacrifice": {
        "name": "The Great Sacrifice",
        "description": "Destroy 25% of Bandung's existing temples, rounded up.",
        "effect": bonus_actions.the_great_sacrifice,
    },
    "betrayal_of_the_genies": {
        "name": "Betrayal of the genies",
        "description": "Permanently remove a third of Gatherer and Builder Genie.",
        "effect": bonus_actions.betrayal_of_the_genies,
    },
    "the_darkness_of_the_night": {
        "name": "The darkness of the night",
        "description": "Reduce all resources to zero.",
        "effect": bonus_actions.the_darkness_of_the_night,
    },
    # "collapse_of_creation": {
    #     "name": "Collapse of Creation",
    #     "description": "Destroy 25 temples, or all temples if fewer than 25 remain.",
    #     "effect": bonus_actions.collapse_of_creation,
    # },
    # "curse_of_the_rooster": {
    #     "name": "Curse of the Rooster",
    #     "description": "For 1 turn, the rooster's appearance probability is 0.5.",
    #     "effect": bonus_actions.curse_of_the_rooster,
    # },
}