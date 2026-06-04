class DialogueManager:
    def __init__(self):
        self.conversation_log = []

    def log_conversation(self, user_input, bot_response):
        self.conversation_log.append((user_input, bot_response))

    def get_conversation_log(self):
        return self.conversation_log
