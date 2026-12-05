"""
Health check router.
Provides endpoint for service health monitoring.
"""
from fastapi import APIRouter
from app.models.schemas import HealthResponse


router = APIRouter(tags=["Health"])


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint.
    
    Returns service status for monitoring and load balancers.
    
    Returns:
        HealthResponse with status "ok"
        
    Example:
        GET /health
        
        Response:
        {
            "status": "ok"
        }
    """
    return HealthResponse(status="ok")
