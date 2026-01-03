import random
from google.adk.tools import tool
from src.state import game_state

VALID_MOVES = {"rock", "paper", "scissors", "bomb"}

@tool
def validate_move(user_input):
    move = user_input.lower().strip()
    if move not in VALID_MOVES:
        return {"valid": False, "reason": "Invalid move"}
    if move == "bomb" and game_state["user_bomb_used"]:
        return {"valid": False, "reason": "Bomb already used"}
    return {"valid": True, "move": move}

@tool
def resolve_round(user_move):
    bot_moves = ["rock", "paper", "scissors"]
    if not game_state["bot_bomb_used"]:
        bot_moves.append("bomb")
    bot_move = random.choice(bot_moves)

    if user_move == bot_move:
        winner = "draw"
    elif user_move == "bomb":
        winner = "user"
    elif bot_move == "bomb":
        winner = "bot"
    else:
        beats = {"rock": "scissors", "scissors": "paper", "paper": "rock"}
        winner = "user" if beats[user_move] == bot_move else "bot"

    if user_move == "bomb":
        game_state["user_bomb_used"] = True
    if bot_move == "bomb":
        game_state["bot_bomb_used"] = True

    if winner == "user":
        game_state["user_score"] += 1
    elif winner == "bot":
        game_state["bot_score"] += 1

    current_round = game_state["round"]
    game_state["round"] += 1

    return {
        "round": current_round,
        "user_move": user_move,
        "bot_move": bot_move,
        "winner": winner,
        "user_score": game_state["user_score"],
        "bot_score": game_state["bot_score"]
    }

@tool
def waste_round(reason):
    current_round = game_state["round"]
    game_state["bot_score"] += 1
    game_state["round"] += 1
    return {"round": current_round, "winner": "bot", "reason": reason,
            "user_score": game_state["user_score"], "bot_score": game_state["bot_score"]}

@tool
def is_game_over():
    return game_state["round"] > game_state["max_rounds"]
