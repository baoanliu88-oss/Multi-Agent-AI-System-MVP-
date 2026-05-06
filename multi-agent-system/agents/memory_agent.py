class MemoryAgent:
    def __init__(self):
        self.memory = []

    def add(self, text):
        self.memory.append(text)

    def get_context(self, top_k=3):
        return "\n".join(self.memory[-top_k:])