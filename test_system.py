import unittest

from core import AICore
from council import AICouncil


class TestAIConsole(unittest.TestCase):

    def test_core_status(self):
        core = AICore()
        status = core.status()

        self.assertEqual(
            status["name"], "AI-CONSOLE"
        )

        self.assertFalse(
            status["ai_connected"]
        )

    def test_council_agents(self):
        council = AICouncil()

        self.assertEqual(
            len(council.agents), 3
        )

    def test_council_discussion(self):
        council = AICouncil()
        question = "How can AI help?"

        results = council.discuss(question)

        self.assertEqual(len(results), 3)

        for result in results:
            self.assertIn(question, result)


if __name__ == "__main__":
    unittest.main()
