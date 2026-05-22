"""Client class for chat program."""
import socket
import threading

from user import User


class Client(User):
    """Klient för chatten"""

    def __init__(self, username):
        super().__init__(username)

        self.client = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        self.client.connect(("127.0.0.1", 5555))

        receive_thread = threading.Thread(
            target=self.receive
        )

        receive_thread.start()

    def send(self, message):
        """Skickar meddelande"""

        full_message = self.send_message(message)

        self.client.send(full_message.encode())

    def receive(self):
        """Tar emot meddelanden"""

        while True:
            try:
                message = self.client.recv(1024).decode()

                print(message)

            except Exception:
                print("Servern stängdes")

                self.client.close()

                break
            