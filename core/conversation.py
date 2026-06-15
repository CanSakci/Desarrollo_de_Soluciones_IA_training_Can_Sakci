class ConversationManager:
    def __init__(self):
        self.history = []

    def add_message(self, role: str, content: str):
        """Añade un mensaje al historial ('user' o 'assistant')"""
        self.history.append({"role": role, "content": content})

    def get_history(self):
        """Retorna el historial completo"""
        return self.history

    def clear_history(self):
        """Limpia la conversación"""
        self.history = []