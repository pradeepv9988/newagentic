"""
DEMO-ONLY authentication -- same approach as the complaint-chatbot
project. Plain in-memory username/password pairs, no hashing, no
database. Good enough to gate a demo UI, not for production use.
"""

DEMO_USERS = {
    "admin": "admin123",
    "shopper": "shopper123",
    "demo": "demo123",
}


def check_credentials(username: str, password: str) -> bool:
    return DEMO_USERS.get(username) == password
