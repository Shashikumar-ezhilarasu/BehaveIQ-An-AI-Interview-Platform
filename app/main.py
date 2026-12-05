"""
FastAPI Application Entry Point
Production-ready backend for HR Conversational AI System
"""
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from contextlib import asynccontextmanager
from app.core.config import settings
from app.db.mongodb import MongoDB
from app.api import auth, chat, health, interview


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager.
    Handles startup and shutdown events.
    """
    # Startup: Connect to MongoDB (or initialize in-memory fallback)
    print(f"🚀 Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    await MongoDB.connect_to_database()
    print("✓ Application startup complete")
    
    yield
    
    # Shutdown: Close database connection
    print("🛑 Shutting down application")
    await MongoDB.close_database_connection()
    print("✓ Application shutdown complete")


# Initialize FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Production-ready backend for Conversational AI HR System",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(health.router)
app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(interview.router)

# Mount reports directory for PDF downloads
os.makedirs("reports", exist_ok=True)
app.mount("/reports", StaticFiles(directory="reports"), name="reports")

# Mount frontend directory for browser UI
frontend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend")
if os.path.exists(frontend_dir):
    app.mount("/frontend", StaticFiles(directory=frontend_dir, html=True), name="frontend")


@app.get("/")
async def root():
    """
    Root endpoint.
    Returns API information and links to documentation and frontend UI.
    """
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "docs": "/docs",
        "redoc": "/redoc",
        "frontend": "/frontend/home.html",
        "voice_interview": "/frontend/voice-interview.html",
        "chat": "/frontend/index.html"
    }


@app.get("/home")
async def home_redirect():
    """Redirect to frontend landing page."""
    return RedirectResponse(url="/frontend/home.html")


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
