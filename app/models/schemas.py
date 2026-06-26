"""Pydantic schemas for request/response validation"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class ChatRequest(BaseModel):
    """Chat request schema"""
    message: str = Field(..., min_length=1, description="User message")
    model: Optional[str] = None
    temperature: Optional[float] = None

    class Config:
        json_schema_extra = {
            "example": {
                "message": "What is artificial intelligence?",
                "model": "gpt-4",
                "temperature": 0.7
            }
        }


class ChatResponse(BaseModel):
    """Chat response schema"""
    message: str
    model: str
    timestamp: datetime
    tokens_used: Optional[int] = None

    class Config:
        json_schema_extra = {
            "example": {
                "message": "Artificial intelligence is...",
                "model": "gpt-4",
                "timestamp": "2024-01-15T10:30:00",
                "tokens_used": 150
            }
        }


class ConversationMessage(BaseModel):
    """Individual conversation message"""
    role: str = Field(..., description="'user' or 'assistant'")
    content: str
    timestamp: datetime


class ConversationHistory(BaseModel):
    """Conversation history schema"""
    messages: List[ConversationMessage]
    total_messages: int


class ErrorResponse(BaseModel):
    """Error response schema"""
    error: str
    detail: Optional[str] = None
    code: Optional[int] = None
