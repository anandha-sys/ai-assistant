"""Command-line interface for AI Assistant"""

import sys
from app.services.ai_service import AIAssistant
from app.config import settings


def main():
    """Main CLI function"""
    print("\n" + "="*60)
    print("AI ASSISTANT - CLI Interface")
    print("="*60)
    print(f"Model: {settings.ai_model}")
    print(f"Temperature: {settings.temperature}")
    print("Commands: 'help', 'clear', 'model', 'exit'")
    print("="*60 + "\n")

    assistant = AIAssistant()

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input.lower() == "exit":
                print("\nGoodbye!")
                break

            if user_input.lower() == "clear":
                assistant.clear_history()
                print("History cleared.\n")
                continue

            if user_input.lower() == "help":
                print(
                    """
Available commands:
  help     - Show this help message
  clear    - Clear conversation history
  model    - Change AI model
  exit     - Exit the program
                """
                )
                continue

            if user_input.lower() == "model":
                model = input("Enter model name (gpt-4, gpt-3.5-turbo, claude-3-sonnet): ").strip()
                if model:
                    assistant.set_model(model)
                    print(f"Model changed to: {model}\n")
                continue

            # Regular chat
            response = assistant.chat(user_input)
            print(f"\nAssistant: {response}\n")

        except KeyboardInterrupt:
            print("\n\nExiting...")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {str(e)}\n")


if __name__ == "__main__":
    main()
