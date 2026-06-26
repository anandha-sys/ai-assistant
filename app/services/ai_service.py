"""AI Service - Core AI Assistant Logic"""

import os
from typing import List, Optional, Dict
from datetime import datetime
from langchain.chat_models import ChatOpenAI, ChatAnthropic
from langchain.schema import HumanMessage, AIMessage, SystemMessage
from app.config import settings


class AIAssistant:
    """AI Assistant with LangChain integration"""

    def __init__(
        self,
        model: Optional[str] = None,
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None,
    ):
        """
        Initialize AI Assistant

        Args:
            model: AI model to use (gpt-4, gpt-3.5-turbo, claude-3-sonnet, etc.)
            system_prompt: Custom system prompt
            temperature: Response creativity (0-1)
        """
        self.model_name = model or settings.ai_model
        self.temperature = temperature or settings.temperature
        self.system_prompt = system_prompt or self._get_default_system_prompt()
        self.conversation_history: List[Dict] = []
        self.llm = self._initialize_llm()

    def _initialize_llm(self):
        """Initialize the language model based on configuration"""
        if "gpt" in self.model_name:
            if not settings.openai_api_key:
                raise ValueError("OPENAI_API_KEY not configured")
            return ChatOpenAI(
                model_name=self.model_name,
                temperature=self.temperature,
                openai_api_key=settings.openai_api_key,
            )
        elif "claude" in self.model_name:
            if not settings.claude_api_key:
                raise ValueError("CLAUDE_API_KEY not configured")
            return ChatAnthropic(
                model_name=self.model_name,
                temperature=self.temperature,
                anthropic_api_key=settings.claude_api_key,
            )
        else:
            raise ValueError(f"Unsupported model: {self.model_name}")

    def _get_default_system_prompt(self) -> str:
        """Get default system prompt"""
        return (
            "You are a helpful, knowledgeable AI assistant. "
            "Provide accurate, thoughtful responses. "
            "Ask clarifying questions when needed."
        )

    def chat(self, user_message: str) -> str:
        """
        Send a message and get a response

        Args:
            user_message: User's message

        Returns:
            AI response
        """
        # Build message list with history
        messages = [SystemMessage(content=self.system_prompt)]

        # Add conversation history
        for msg in self.conversation_history:
            if msg["role"] == "user":
                messages.append(HumanMessage(content=msg["content"]))
            else:
                messages.append(AIMessage(content=msg["content"]))

        # Add current message
        messages.append(HumanMessage(content=user_message))

        # Get response
        response = self.llm(messages)
        ai_response = response.content

        # Store in history
        self.conversation_history.append(
            {"role": "user", "content": user_message, "timestamp": datetime.now()}
        )
        self.conversation_history.append(
            {"role": "assistant", "content": ai_response, "timestamp": datetime.now()}
        )

        # Limit history size
        if len(self.conversation_history) > settings.max_history:
            self.conversation_history = self.conversation_history[-settings.max_history :]

        return ai_response

    def clear_history(self) -> None:
        """Clear conversation history"""
        self.conversation_history = []

    def get_history(self) -> List[Dict]:
        """Get conversation history"""
        return self.conversation_history.copy()

    def set_model(self, model: str) -> None:
        """Change the AI model"""
        self.model_name = model
        self.llm = self._initialize_llm()

    def set_system_prompt(self, prompt: str) -> None:
        """Update system prompt"""
        self.system_prompt = prompt
