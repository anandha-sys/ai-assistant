"""Test suite for chat functionality"""

import pytest
from app.models.schemas import ChatRequest, ChatResponse
from app.services.ai_service import AIAssistant


@pytest.fixture
def assistant():
    """Create an AI assistant instance for testing"""
    return AIAssistant(model="gpt-3.5-turbo")


class TestAIAssistant:
    """Test cases for AI Assistant"""

    def test_assistant_initialization(self, assistant):
        """Test assistant initializes correctly"""
        assert assistant is not None
        assert assistant.model_name == "gpt-3.5-turbo"
        assert assistant.temperature == 0.7

    def test_clear_history(self, assistant):
        """Test clearing conversation history"""
        assistant.clear_history()
        assert len(assistant.get_history()) == 0

    def test_system_prompt(self, assistant):
        """Test custom system prompt"""
        custom_prompt = "You are a helpful assistant"
        assistant.set_system_prompt(custom_prompt)
        assert assistant.system_prompt == custom_prompt

    def test_model_change(self, assistant):
        """Test changing AI model"""
        assistant.set_model("gpt-4")
        assert assistant.model_name == "gpt-4"


class TestChatRequest:
    """Test cases for ChatRequest schema"""

    def test_valid_request(self):
        """Test valid chat request"""
        request = ChatRequest(message="Hello")
        assert request.message == "Hello"

    def test_empty_message(self):
        """Test empty message validation"""
        with pytest.raises(ValueError):
            ChatRequest(message="")
