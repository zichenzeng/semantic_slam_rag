from agents.perception_agent import PerceptionAgent
from agents.decision_agent import DecisionAgent
from rag.vector_store import KnowledgeAgent
from slam.semantic_map import SemanticMap

def main():
    perception_agent = PerceptionAgent()
    knowledge_agent = KnowledgeAgent()
    decision_agent = DecisionAgent()
    semantic_map = SemanticMap()

    instruction = "Go to area B and scout"

    for step in range(5):
        print(f"\n=== STEP {step} ===")

        perception = perception_agent.perceive()
        print("Perception:", perception)

        semantic_map.update(perception)
        context = semantic_map.get_context()

        knowledge = knowledge_agent.query(str(context))
        print("Knowledge:", knowledge)

        action = decision_agent.decide(instruction, context, knowledge)
        print("Action:", action)

if __name__ == "__main__":
    main()
