"""GUI for chat program."""
import tkinter as tk

from client import Client


class ChatGUI:
    """Grafiskt gränssnitt"""

    def __init__(self):

        self.client = Client("Aryam")

        self.window = tk.Tk()

        self.window.title("Chatprogram")

        self.chat_box = tk.Text(self.window)

        self.chat_box.pack()

        self.input_field = tk.Entry(self.window)

        self.input_field.pack()

        self.send_button = tk.Button(
            self.window,
            text="Skicka",
            command=self.send_message
        )

        self.send_button.pack()

    def send_message(self):
        """Skickar meddelande"""

        message = self.input_field.get()

        self.client.send(message)

        self.input_field.delete(0, tk.END)

    def run(self):
        """Startar GUI"""

        self.window.mainloop()


if __name__ == "__main__":
    gui = ChatGUI()

    gui.run()
    