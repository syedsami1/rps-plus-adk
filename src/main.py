from src.agent import referee_agent
from src.state import game_state
from src.tools import is_game_over

def run_game():
    print("Rules: Best of 3 rounds. Moves: rock, paper, scissors, bomb (once per game). Bomb beats all. Invalid move wastes the round.\n")

    while True:
        if is_game_over():
            print("\n=== GAME OVER ===")
            print(f"Score → You: {game_state['user_score']} | Bot: {game_state['bot_score']}")
            if game_state["user_score"] > game_state["bot_score"]:
                print("🏆 You win!")
            elif game_state["bot_score"] > game_state["user_score"]:
                print("🤖 Bot wins!")
            else:
                print("🤝 It's a draw!")
            break

        user_input = input(f"Round {game_state['round']} — Your move: ")
        response = referee_agent.run(user_input)
        print(response)

if __name__ == "__main__":
    run_game()
