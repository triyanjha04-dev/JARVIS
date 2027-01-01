from collections import deque

class ConversationManager:

    def __init__(self, system_prompt, max_turns=10):

        self.system_prompt = system_prompt
        self.max_turns=max_turns

        self.history = deque(maxlen=max_turns)
    def add_turn(self, user_input, assistant_reply):

        self.history.append((
            {"role": "user", "content": user_input},
            {"role": "assistant", "content": assistant_reply}
        ))
    def get_messages(self, user_input):

        messages = [
            {
                "role": "system",
                "content": self.system_prompt
            }
        ]

        for user, assistant in self.history:
            messages.extend([user, assistant])

        messages.append({
            "role": "user",
            "content": user_input
        })

        return messages
    def clear(self):
        self.history.clear()
    def __len__(self):
        return len(self.history)
    def history(self):
        return (i for i in self.history)
    def memory(self):
        return f"currently storing {len(self.history)}out of {self.max_turns}conversation turns"