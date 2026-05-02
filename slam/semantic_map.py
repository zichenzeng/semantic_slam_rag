class SemanticMap:
    def __init__(self):
        self.map = []

    def update(self, perception):
        self.map.append(perception)

    def get_context(self):
        return self.map[-3:]
