def init_game_state():
    return {
        "round": 1,
        "max_rounds": 3,
        "user_score": 0,
        "bot_score": 0,
        "user_bomb_used": False,
        "bot_bomb_used": False
    }

game_state = init_game_state()
