
import sqlite3
from datetime import datetime


DATABASE = "assistant_memory.db"


def create_database():
    """Create the conversation memory database."""

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT NOT NULL,
            assistant_response TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("Memory database initialized successfully.")


def save_conversation(user_message, assistant_response):
    """Save one conversation to permanent memory."""

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    timestamp = datetime.now().isoformat(
        timespec="seconds"
    )

    cursor.execute("""
        INSERT INTO conversations (
            user_message,
            assistant_response,
            timestamp
        )
        VALUES (?, ?, ?)
    """, (
        user_message,
        assistant_response,
        timestamp
    ))

    connection.commit()
    connection.close()


def get_recent_conversations(limit=5):
    """Retrieve the most recent conversations."""

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT user_message, assistant_response, timestamp
        FROM conversations
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    conversations = cursor.fetchall()

    connection.close()

    return conversations


def clear_memory():
    """Delete all saved conversations."""

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("DELETE FROM conversations")

    connection.commit()
    connection.close()

    print("Conversation memory cleared.")


if __name__ == "__main__":

    create_database()

    print("\nTesting conversation storage...")

    save_conversation(
        "What is artificial intelligence?",
        "Artificial intelligence enables machines to perform tasks that normally require human intelligence."
    )

    conversations = get_recent_conversations()

    for conversation in conversations:
        print("\nUser:", conversation[0])
        print("Assistant:", conversation[1])
        print("Time:", conversation[2])
