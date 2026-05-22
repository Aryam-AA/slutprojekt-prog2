"""User class for chat program."""
class User:
    """Grundklass för användare"""

    def __init__(self, username):
        self.username = username

    def send_message(self, message):
        """Skapar ett meddelande"""
        return f"{self.username}: {message}"
    