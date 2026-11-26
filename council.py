class ResearchAgent:
    def run(self, question):
        return f"Research perspective: {question}"


class AnalystAgent:
    def run(self, question):
        return f"Analysis perspective: {question}"


class CriticAgent:
    def run(self, question):
        return f"Critical review: {question}"


class AICouncil:
    def __init__(self):
        self.agents = [
            ResearchAgent(),
            AnalystAgent(),
            CriticAgent()
        ]

    def discuss(self, question):
        results = []

        for agent in self.agents:
            results.append(agent.run(question))

        return results
