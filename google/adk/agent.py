class Agent:
    def __init__(self, name, instructions, tools):
        self.name = name
        self.instructions = instructions
        self.tools = {t.__name__: t for t in tools}

    def run(self, user_input):
        validate = self.tools["validate_move"]
        resolve = self.tools["resolve_round"]
        waste = self.tools["waste_round"]

        result = validate(user_input)
        if not result["valid"]:
            output = waste(result["reason"])
            return f"Round {output['round']} wasted. Bot wins.\nReason: {output['reason']}"
        round_result = resolve(result["move"])
        return (
            f"Round {round_result['round']}:\n"
            f"You: {round_result['user_move']}, Bot: {round_result['bot_move']}\n"
            f"Winner: {round_result['winner']}\n"
            f"Score → You: {round_result['user_score']} | Bot: {round_result['bot_score']}"
        )
