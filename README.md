<div align="center">

# 🏛️ Temple Management Game

*A Python command-line strategy game inspired by the legend of **Bandung Bondowoso** and **Roro Jonggrang**. Gather materials, summon genies, and build **100 temples** before time runs out.*

</div>

<br>

## 🎯 Purpose of the project

This project is intended to:

- 🐍 Learn the basics of Python by building a command-line game.
- 🎮 Explore game design by creating and balancing its rules, mechanics, and player experience.

---

## 🗂️ Project layout

- 📁 `game/` — game files:
  - 📄 `menu.py` — starts the main menu, game, or tutorial.
  - 🪄 `bonus/` — bonus definitions and effects.
  - 🃏 `cards/` — card definitions and effects.
  - 🐓 `roro/` — Roro's action definitions and effects.
  - 🖥️ `support/` — shared terminal-output helpers.
  - ⚙️ `core/` — game state, main game, tutorial, and production phases.
- 📚 `docs/` — reference pages for cards, Roro's actions, and bonuses.
- 🌐 `index.html` — root HTML page, currently reserved for web content.
- 🙈 `.gitignore` — project ignore rules.

---

## ▶️ Run the game

> Run `python game/menu.py` from the project directory.

---

## ⚙️ Game mechanics

### 🎯 Goal and difficulty

- Build **100 temples** before the turn limit.
- **Easy** has 50 turns, **Medium** 40, and **Hard** 30. Easy disables the rooster-ending chance.

### 🃏 Turns and cards

- Play cards until you skip, run out, or play an end-turn card.
- The hand limit is **10**. Use `stats` for status and `help` for card descriptions.
- Draw one additional card every 10 turns.

### 🎁 Bonuses

- Every third turn, receive one positive and one negative bonus.
- Rerolls cost 3 of each resource, increasing by 1 per reroll.

### 🏗️ Production and Roro

- **Gatherers** collect 1–5 of each resource; upgraded Gatherers collect 3–6.
- **Builders** attempt one temple per turn, spending 1–3 of each resource; upgraded Builders attempt two.
- **Divine Acceleration** doubles production for five turns. Roro acts after production unless skipped.
- Reach **100 temples** to win; running out of turns means morning and a loss.

For exact [card weights](docs/cards.md), [Roro action weights](docs/roro.md), and [bonus effects](docs/bonus.md), see the reference pages.

---

## 🤖 AI usage

Claude and Copilot assisted with generating:
* README and the docs
* `index.html` for the UIs
* ASCII arts in the game

---

<sub>Inspired by IF1210 Programming Fundamentals - Project #1</sub>