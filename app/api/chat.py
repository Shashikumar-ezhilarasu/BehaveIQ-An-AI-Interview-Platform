"""
Chat router.
Handles conversational interactions and session history.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict
from app.models.schemas import ChatRequest, ChatResponse, SessionHistoryResponse, MessageSchema
from app.core.security import get_current_user
from app.services.chat_service import chat_service


router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: Dict = Depends(get_current_user)
):
    """
    Process a chat message and return AI response.
    
    This endpoint:
    1. Validates JWT authentication
    2. Creates session if it doesn't exist
    3. Stores user message
    4. Generates AI response using conversation context
    5. Detects intent and calculates confidence
    6. Stores bot response
    7. Returns structured response
    
    Args:
        request: Chat request with session_id, user_id, and message
        current_user: Authenticated user from JWT token
        
    Returns:
        ChatResponse with reply, intent, confidence, session_id, and timestamp
        
    Raises:
        HTTPException: If validation fails or processing error occurs
        
    Example:
        POST /chat
        Headers: Authorization: Bearer <token>
        {
            "session_id": "550e8400-e29b-41d4-a716-446655440000",
            "user_id": "candidate_123",
            "message": "Tell me about this job role"
        }
        
        Response:
        {
            "reply": "This role focuses on backend development...",
            "intent": "job_description",
            "confidence": 0.91,
            "session_id": "550e8400-e29b-41d4-a716-446655440000",
            "timestamp": "2026-02-05T10:30:45.123456"
        }
    """
    try:
        # Validate that user_id matches authenticated user
        if request.user_id != current_user["user_id"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User ID mismatch"
            )
        
        # Process message through chat service
        response = await chat_service.process_message(
            session_id=request.session_id,
            user_id=request.user_id,
            message=request.message
        )
        
        return ChatResponse(**response)
        
    except HTTPException:
        raise
    except Exception as e:
        # Handle unexpected errors gracefully
        print(f"Chat endpoint error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error processing chat message"
        )


@router.get("/session/{session_id}", response_model=SessionHistoryResponse)
async def get_session_history(
    session_id: str,
    current_user: Dict = Depends(get_current_user)
):
    """
    Retrieve complete session history.
    
    Returns all messages in chronological order for the specified session.
    
    Args:
        session_id: Session identifier (UUID)
        current_user: Authenticated user from JWT token
        
    Returns:
        SessionHistoryResponse with session_id and list of messages
        
    Raises:
        HTTPException: If session not found or unauthorized
        
    Example:
        GET /chat/session/550e8400-e29b-41d4-a716-446655440000
        Headers: Authorization: Bearer <token>
        
        Response:
        {
            "session_id": "550e8400-e29b-41d4-a716-446655440000",
            "messages": [
                {
                    "sender": "user",
                    "message": "Tell me about the role",
                    "timestamp": "2026-02-05T10:30:00.000000"
                },
                {
                    "sender": "bot",
                    "message": "This role focuses on...",
                    "timestamp": "2026-02-05T10:30:02.000000"
                }
            ]
        }
    """
    try:
        # Get session history
        messages = await chat_service.get_session_history(session_id)
        
        # Format messages for response
        formatted_messages = [
            MessageSchema(
                sender=msg["sender"],
                message=msg["message"],
                timestamp=msg["timestamp"]
            )
            for msg in messages
        ]
        
        return SessionHistoryResponse(
            session_id=session_id,
            messages=formatted_messages
        )
        
    except Exception as e:
        print(f"Session history error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error retrieving session history"
        )
