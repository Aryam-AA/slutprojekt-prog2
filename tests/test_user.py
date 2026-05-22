import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from user import User


def test_user():
    """Testar username"""

    user = User("Alex")

    assert user.username == "Alex"


def test_message():
    """Testar meddelande"""

    user = User("Alex")

    assert user.send_message("Hej") == "Alex: Hej"


test_user()
test_message()

print("Alla tester fungerar!")
