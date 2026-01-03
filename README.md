
# 🎮 Rock-Paper-Scissors-Plus AI Referee

## Overview
This is a minimal AI-powered referee for **Rock-Paper-Scissors-Plus**, implemented using a **Google ADK-style agent + tools architecture**.  
The AI enforces rules, tracks scores, handles invalid inputs, and ends the game automatically after 3 rounds.

- Uses **ADK Agent** to orchestrate the game
- Uses **ADK Tools** for move validation, round resolution, and state updates
- Game state is stored outside prompts for persistence
- Local **ADK stubs** allow running the game in any environment

---

## 🎲 Game Rules
- Best of 3 rounds
- Moves: `rock`, `paper`, `scissors`, `bomb`
- **Bomb** can be used **once per player**
- Bomb beats all other moves
- Bomb vs bomb → draw
- Invalid input wastes the round

---

## 🛠 Local ADK Stub
Because Google ADK is **not publicly available**, a minimal local stub is included in `google/adk/`:

- Provides `Agent` class and `@tool` decorator
- Allows the code to run locally
- In an internal Google environment, the stub would be removed and the code would work with the real ADK **without changes**

---

## 🏃 Running the Game

Open your terminal in the project folder and run:

```bash
python -m src.main
````

You will see the rules and be prompted for your moves.
Here is a **sample game session**:

```
Rules: Best of 3 rounds. Moves: rock, paper, scissors, bomb (once per game). Bomb beats all. Invalid move wastes the round.

Round 1 — Your move: paper
Round 1:
You: paper, Bot: bomb
Winner: bot
Score → You: 0 | Bot: 1

Round 2 — Your move: bomb
Round 2:
You: bomb, Bot: rock
Winner: user
Score → You: 1 | Bot: 1

Round 3 — Your move: rock
Round 3:
You: rock, Bot: scissors
Winner: user
Score → You: 2 | Bot: 1

=== GAME OVER ===
Score → You: 2 | Bot: 1
🏆 You win!
```

---

## 🎯 Features

* **Agent-based design** separates intent understanding from logic and response generation
* **Tools handle game logic**: validation, resolution, scoring, and round management
* **Persistent state** ensures bomb usage is tracked and rounds are counted
* **Graceful handling of invalid inputs**
* Automatic **end of game** after 3 rounds

