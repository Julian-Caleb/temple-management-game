# Cards

Cards are drawn at the start of each turn according to their relative weights. A card's draw probability is its weight divided by the total weight of all cards. The starting hand limit is 10.

| Title | Description | Weight |
|---|---|---:|
| I call you! The Gatherer! | Summon a Gatherer Genie. It collects 1–5 of each resource per turn. | `0.8` |
| Arise! My Builder! | Summon a Builder Genie. It attempts to build one temple per turn, spending 1–3 of each resource. | `0.8` |
| The Sands of Time | Gain 3 sand. | `0.5` |
| The Mountain's Bounty | Gain 3 stone. | `0.5` |
| The Sacred Reservoir | Gain 3 water. | `0.5` |
| Jackpot! | Gain 5 sand, 5 stone, and 5 water. Ends your turn. | `0.3` |
| Arcane Transmutation | Convert one regular Gatherer Genie to a Builder Genie or one regular Builder Genie to a Gatherer Genie. Upgraded genies cannot be selected. | `0.5` |
| Be Patient, Darling | Make Roro skip her next turn. Ends your turn. | `0.3` |
| I will gather for you, my lord | Spend 5 of each resource to upgrade a Gatherer Genie; the upgraded genie gathers 3–6 of each resource per turn. | `0.3` |
| My life is to build for you, my lord | Spend 5 of each resource to upgrade a Builder Genie; the upgraded genie attempts two temples per turn. | `0.3` |

The two upgrade cards do not end your turn in the current implementation, despite their in-game descriptions saying that they do. If an upgrade cannot be performed because you lack resources or the required genie, the card is returned to your hand. Arcane Transmutation is also returned if there are no regular genies to swap.
