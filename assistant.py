
import ollama

from memory import (
    create_database,
    save_conversation,
    get_recent_conversations
)


MODEL = "qwen3:4b-instruct"


def initialize_assistant():
    """Initialize persistent memory."""
    create_database()


def ask_assistant(user_message):
    """Generate an answer using Qwen3 and saved conversation history."""

    try:
        history = get_recent_conversations(limit=5)

        messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful AI research assistant. "
                    "Use the conversation history when relevant. "
                    "If you do not know something, say so clearly."
                )
            }
        ]

        # Restore previous conversations in chronological order
        for user, assistant, timestamp in reversed(history):
            messages.append({
                "role": "user",
                "content": user
            })

            messages.append({
                "role": "assistant",
                "content": assistant
            })

        messages.append({
            "role": "user",
            "content": user_message
        })

        response = ollama.chat(
            model=MODEL,
            messages=messages,
            options={
                "temperature": 0,
                "num_ctx": 8192
            }
        )

        answer = response["message"]["content"].strip()

        # Save the new conversation
        save_conversation(user_message, answer)

        return answer

    except Exception as error:
        return f"Assistant error: {error}"


if __name__ == "__main__":
    initialize_assistant()

    print("\nAI Research Assistant is ready.")

    question = input("\nAsk a question: ")

    answer = ask_assistant(question)

    print("\nAssistant:", answer)
