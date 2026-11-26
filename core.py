class AICore:
    def __init__(self):
        self.name = "AI-CONSOLE"
        self.version = "0.1.0"
        self.connected = False

    def status(self):
        return {
            "name": self.name,
            "version": self.version,
            "ai_connected": self.connected
        }

    def process(self, user_input):
        user_input = user_input.strip()

        if not user_input:
            return "Please enter a message."

        if not self.connected:
            return (
                "AI engine is not connected yet. "
                "Your message was received successfully."
            )

        return "Processing your request..."
