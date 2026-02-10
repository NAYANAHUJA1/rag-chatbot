# memory.py
# Simple short-term memory for conversation context

class ConversationMemory:
    def __init__(self, max_turns=3):
        self.max_turns = max_turns
        self.history = []

    def add_user_message(self, message):
        self.history.append(message)

        # Keep only last N messages
        if len(self.history) > self.max_turns:
            self.history.pop(0)

    def get_context(self):
        """
        Returns conversation context as a single string.
        """
        return " ".join(self.history)

    def clear(self):
        self.history = []
