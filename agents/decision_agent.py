from planner.react_planner import ReActPlanner

class DecisionAgent:
    def __init__(self):
        self.planner = ReActPlanner()

    def decide(self, instruction, perception, knowledge):
        return self.planner.plan(instruction, perception, knowledge)
