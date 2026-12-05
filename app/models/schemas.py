"""
Pydantic models for request/response validation and serialization.
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# Authentication Models
class TokenRequest(BaseModel):
    """Request model for authentication."""
    user_id: str = Field(..., description="User identifier")


class TokenResponse(BaseModel):
    """Response model for authentication token."""
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type")


# Chat Models
class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    session_id: str = Field(..., description="Unique session identifier (UUID)")
    user_id: str = Field(..., description="User identifier")
    message: str = Field(..., description="User message", min_length=1)


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    reply: str = Field(..., description="Bot response")
    intent: str = Field(..., description="Detected intent")
    confidence: float = Field(..., description="Confidence score", ge=0.0, le=1.0)
    session_id: str = Field(..., description="Session identifier")
    timestamp: str = Field(..., description="Response timestamp (ISO-8601)")


# Session History Models
class MessageSchema(BaseModel):
    """Schema for a single message."""
    sender: str = Field(..., description="Message sender (user or bot)")
    message: str = Field(..., description="Message content")
    timestamp: datetime = Field(..., description="Message timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class SessionHistoryResponse(BaseModel):
    """Response model for session history."""
    session_id: str = Field(..., description="Session identifier")
    messages: List[MessageSchema] = Field(..., description="Ordered list of messages")


# Health Check Model
class HealthResponse(BaseModel):
    """Response model for health check."""
    status: str = Field(default="ok", description="Service status")
