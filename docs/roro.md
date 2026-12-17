# Roro's Actions

Roro takes an action after the gathering and building phases unless a card has made her skip a turn. Weights are relative inputs to the random action selection; an action's chance is its weight divided by the sum of the active weights.

| Title | Description | Weight |
|---|---|---:|
| Go away! | Remove one regular Gatherer or Builder Genie, if any remain. | `0.1` |
| Down with the earth! | Destroy one temple, if Bandung has one. | `0.1` |
| A quiet night | Roro takes no action. | `0.8` |
| A moment of darkness | Bandung loses his next turn. | `0.2` |
| Theft of fortune | Steal 1–2 of each resource when possible; a resource is not reduced below zero. | `0.2` |
| The Rooster's Cry | End the game by adding one temple before the loss. | `0.0` |

These are the initial weights at zero temples. The first three weights are calculated from the temple count when the Roro action table is imported and do not update afterward. The rooster weight starts at `0.0` and can become positive during play: it is excluded when disabled or while the temple count is below 80. Otherwise its configured chance is `rooster_cry_start × temples / 80`, which the game converts into a relative weight. `rooster_cry_start` is 0 on Easy, 0.00005 on Medium, and 0.0001 on Hard. When the turn limit is reached, the game invokes The Rooster's Cry directly.
