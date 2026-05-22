"""Server class for chat program."""
import socket
import threading


class Server:
    """Server för chatten"""

    def __init__(self):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        self.server.bind(("127.0.0.1", 5555))
        self.server.listen()

        self.clients = []

    def broadcast(self, message):
        """Skickar meddelande till alla"""
        for client in self.clients:
            client.send(message)

    def handle_client(self, client):
        """Tar emot meddelanden"""
        while True:
            try:
                message = client.recv(1024)
                self.broadcast(message)

            except Exception:
                self.clients.remove(client)
                client.close()
                break

    def start(self):
        """Startar servern"""

        print("Servern är startad...")

        while True:
            client, address = self.server.accept()

            print(f"Ansluten: {address}")

            self.clients.append(client)

            thread = threading.Thread(
                target=self.handle_client,
                args=(client,)
            )

            thread.start()


if __name__ == "__main__":
    server = Server()
    server.start()
    