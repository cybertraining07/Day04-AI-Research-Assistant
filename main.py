
from assistant import initialize_assistant, ask_assistant
from memory import get_recent_conversations, clear_memory


def show_history():
    """Display recent conversations."""

    conversations = get_recent_conversations(limit=10)

    if not conversations:
        print("\nNo conversation history found.")
        return

    print("\nRECENT CONVERSATIONS")
    print("-" * 50)

    for user, assistant, timestamp in reversed(conversations):
        print(f"\nTime: {timestamp}")
        print(f"You: {user}")
        print(f"Assistant: {assistant}")


def main():
    initialize_assistant()

    print("\n" + "=" * 50)
    print("AI RESEARCH ASSISTANT")
    print("=" * 50)

    print("\nCommands: history | clear | exit")

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "exit":
            print("\nGoodbye!")
            break

        elif user_input.lower() == "history":
            show_history()

        elif user_input.lower() == "clear":
            confirmation = input(
                "Are you sure you want to clear memory? (yes/no): "
            )

            if confirmation.lower() == "yes":
                clear_memory()
            else:
                print("Memory was not cleared.")

        else:
            answer = ask_assistant(user_input)
            print("\nAssistant:", answer)


if __name__ == "__main__":
    main()
