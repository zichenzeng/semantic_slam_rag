from llm.llm_wrapper import call_llm

class ReActPlanner:
    def plan(self, instruction, perception, knowledge):
        prompt = f"""
You are a robot decision system.

Instruction: {instruction}

Perception: {perception}

Knowledge:
{knowledge}

Think step by step (ReAct):

1. Analyze environment
2. Consider risks
3. Plan safe path
4. Output action

Action format:
Twist(linear_x, angular_z)
"""
        return call_llm(prompt)
