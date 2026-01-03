from google.adk.agent import Agent
from src.tools import validate_move, resolve_round, waste_round, is_game_over

referee_agent = Agent(
    name="RPSPlusReferee",
    instructions="Referee for Rock-Paper-Scissors-Plus. Validate, resolve rounds, and stop after 3 rounds.",
    tools=[validate_move, resolve_round, waste_round, is_game_over]
)
