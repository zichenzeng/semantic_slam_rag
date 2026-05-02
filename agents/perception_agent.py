import random

class PerceptionAgent:
    def __init__(self):
        pass

    def perceive(self):
        scenarios = [
            {"front": "mud", "left": "clear", "right": "obstacle"},
            {"front": "clear", "left": "obstacle", "right": "clear"},
            {"front": "stairs", "left": "clear", "right": "unknown_device"}
        ]
        return random.choice(scenarios)
