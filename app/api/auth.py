"""
Authentication router.
Handles JWT token generation for user authentication.
"""
from fastapi import APIRouter, HTTPException, status
from datetime import timedelta
from app.models.schemas import TokenRequest, TokenResponse
from app.core.security import create_access_token
from app.core.config import settings


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/token", response_model=TokenResponse)
async def login(request: TokenRequest):
    """
    Generate JWT access token for user authentication.
    
    In production, this would validate credentials against a user database.
    For this implementation, we accept any user_id and generate a token.
    
    Args:
        request: Token request containing user_id
        
    Returns:
        TokenResponse with access_token and token_type
        
    Example:
        POST /auth/token
        {
            "user_id": "candidate_123"
        }
        
        Response:
        {
            "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
            "token_type": "bearer"
        }
    """
    # In production, validate credentials here
    # For now, we accept any user_id
    
    if not request.user_id or len(request.user_id.strip()) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="user_id cannot be empty"
        )
    
    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": request.user_id},
        expires_delta=access_token_expires
    )
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer"
    )
