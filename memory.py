class ConversationMemory:
    def __init__(self, max_messages=12):
        self.history = []
        self.max_messages = max_messages

    def add_message(self, role, content):
        self.history.append({
            "role": role,
            "content": content
        })
        self._trim_memory()

    def _trim_memory(self):
        if len(self.history) > self.max_messages:
            self.history = self.history[-self.max_messages:]

    def get_context_window(self):
        return self.history

    def clear(self):
        self.history = []