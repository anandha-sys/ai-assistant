"""Chat router - API endpoints for chat functionality"""

from fastapi import APIRouter, HTTPException
from datetime import datetime
from app.models.schemas import ChatRequest, ChatResponse, ConversationHistory, ConversationMessage
from app.services.ai_service import AIAssistant

router = APIRouter(prefix="/api", tags=["chat"])

# Global assistant instance
assistant: AIAssistant = None


def initialize_assistant():
    """Initialize the global assistant"""
    global assistant
    if assistant is None:
        assistant = AIAssistant()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Send a message to the AI assistant

    Args:
        request: Chat request with message

    Returns:
        ChatResponse with AI response
    """
    try:
        initialize_assistant()

        # Change model if specified
        if request.model:
            assistant.set_model(request.model)

        # Update temperature if specified
        if request.temperature is not None:
            assistant.temperature = request.temperature

        # Get response
        response = assistant.chat(request.message)

        return ChatResponse(
            message=response,
            model=assistant.model_name,
            timestamp=datetime.now(),
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal error: {str(e)}")


@router.get("/history", response_model=ConversationHistory)
async def get_history() -> ConversationHistory:
    """
    Get conversation history

    Returns:
        List of all messages in conversation
    """
    try:
        initialize_assistant()
        history = assistant.get_history()

        messages = [
            ConversationMessage(
                role=msg["role"],
                content=msg["content"],
                timestamp=msg["timestamp"],
            )
            for msg in history
        ]

        return ConversationHistory(messages=messages, total_messages=len(messages))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/clear-history")
async def clear_history():
    """
    Clear conversation history

    Returns:
        Success message
    """
    try:
        initialize_assistant()
        assistant.clear_history()
        return {"message": "History cleared successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
