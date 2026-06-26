"""Example usage of the AI Assistant"""

from app.services.ai_service import AIAssistant
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def example_basic_chat():
    """Example 1: Basic chat"""
    print("\n=== Example 1: Basic Chat ===")
    assistant = AIAssistant(model="gpt-4")

    response = assistant.chat("What is artificial intelligence?")
    print(f"Q: What is artificial intelligence?")
    print(f"A: {response}\n")


def example_custom_system_prompt():
    """Example 2: Custom system prompt"""
    print("\n=== Example 2: Custom System Prompt ===")
    system_prompt = "You are a Python expert. Answer questions about Python programming."
    assistant = AIAssistant(model="gpt-4", system_prompt=system_prompt)

    response = assistant.chat("How do I read a file in Python?")
    print(f"Q: How do I read a file in Python?")
    print(f"A: {response}\n")


def example_conversation():
    """Example 3: Multi-turn conversation"""
    print("\n=== Example 3: Multi-turn Conversation ===")
    assistant = AIAssistant(model="gpt-4")

    messages = [
        "What is machine learning?",
        "Can you give me an example?",
        "How is it different from deep learning?",
    ]

    for msg in messages:
        response = assistant.chat(msg)
        print(f"Q: {msg}")
        print(f"A: {response}\n")


def example_clear_history():
    """Example 4: Clear history"""
    print("\n=== Example 4: Clear History ===")
    assistant = AIAssistant(model="gpt-4")

    assistant.chat("First message")
    print(f"History length before clear: {len(assistant.get_history())}")

    assistant.clear_history()
    print(f"History length after clear: {len(assistant.get_history())}")


def example_different_models():
    """Example 5: Using different models"""
    print("\n=== Example 5: Different Models ===")
    assistant = AIAssistant(model="gpt-3.5-turbo")

    response1 = assistant.chat("Hello!")
    print(f"GPT-3.5 response: {response1[:100]}...\n")

    assistant.set_model("gpt-4")
    response2 = assistant.chat("Hello again!")
    print(f"GPT-4 response: {response2[:100]}...\n")


if __name__ == "__main__":
    try:
        example_basic_chat()
        example_custom_system_prompt()
        example_conversation()
        example_clear_history()
        # example_different_models()  # Uncomment to test model switching
    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure to:")
        print("1. Set your API keys in .env file")
        print("2. Run: pip install -r requirements.txt")
