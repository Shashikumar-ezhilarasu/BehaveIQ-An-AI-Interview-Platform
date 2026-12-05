"""
Repository pattern for database operations.
Provides abstraction layer for MongoDB CRUD operations.
"""
from datetime import datetime
from typing import List, Optional, Dict, Any
from app.db.mongodb import get_db


class SessionRepository:
    """
    Repository for session-related database operations.
    """
    
    @staticmethod
    async def create_session(session_id: str, user_id: str) -> Dict[str, Any]:
        """
        Create a new chat session.
        
        Args:
            session_id: Unique session identifier
            user_id: User identifier
            
        Returns:
            Created session document
        """
        db = get_db()
        session = {
            "session_id": session_id,
            "user_id": user_id,
            "started_at": datetime.utcnow(),
            "status": "active"
        }
        
        await db.sessions.insert_one(session)
        return session
    
    @staticmethod
    async def get_session(session_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a session by ID.
        
        Args:
            session_id: Session identifier
            
        Returns:
            Session document or None
        """
        db = get_db()
        return await db.sessions.find_one({"session_id": session_id})
    
    @staticmethod
    async def session_exists(session_id: str) -> bool:
        """
        Check if a session exists.
        
        Args:
            session_id: Session identifier
            
        Returns:
            True if session exists, False otherwise
        """
        db = get_db()
        count = await db.sessions.count_documents({"session_id": session_id})
        return count > 0


class MessageRepository:
    """
    Repository for message-related database operations.
    """
    
    @staticmethod
    async def add_message(
        session_id: str,
        sender: str,
        message: str,
        timestamp: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """
        Add a message to the database.
        
        Args:
            session_id: Session identifier
            sender: Message sender (user or bot)
            message: Message content
            timestamp: Message timestamp (defaults to current time)
            
        Returns:
            Created message document
        """
        db = get_db()
        msg = {
            "session_id": session_id,
            "sender": sender,
            "message": message,
            "timestamp": timestamp or datetime.utcnow()
        }
        
        await db.messages.insert_one(msg)
        return msg
    
    @staticmethod
    async def get_session_messages(
        session_id: str,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Retrieve messages for a session, ordered by timestamp.
        
        Args:
            session_id: Session identifier
            limit: Maximum number of messages to retrieve
            
        Returns:
            List of message documents
        """
        db = get_db()
        cursor = db.messages.find({"session_id": session_id}).sort("timestamp", 1)
        
        if limit:
            cursor = cursor.limit(limit)
        
        return await cursor.to_list(length=None)
    
    @staticmethod
    async def get_recent_messages(session_id: str, count: int = 10) -> List[Dict[str, Any]]:
        """
        Get the N most recent messages for context window.
        
        Args:
            session_id: Session identifier
            count: Number of recent messages to retrieve
            
        Returns:
            List of recent messages
        """
        db = get_db()
        cursor = db.messages.find({"session_id": session_id}).sort("timestamp", -1).limit(count)
        messages = await cursor.to_list(length=None)
        return list(reversed(messages))  # Reverse to chronological order


class BotResponseRepository:
    """
    Repository for bot response logging and analytics.
    """
    
    @staticmethod
    async def log_response(
        session_id: str,
        response: str,
        intent: str,
        confidence: float,
        timestamp: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """
        Log a bot response with metadata.
        
        Args:
            session_id: Session identifier
            response: Bot response text
            intent: Detected intent
            confidence: Confidence score
            timestamp: Response timestamp
            
        Returns:
            Created response document
        """
        db = get_db()
        log_entry = {
            "session_id": session_id,
            "response": response,
            "intent": intent,
            "confidence": confidence,
            "timestamp": timestamp or datetime.utcnow()
        }
        
        await db.bot_responses.insert_one(log_entry)
        return log_entry


class EvaluationLogRepository:
    """
    Repository for evaluation logs.
    Prepared for future evaluation and analytics features.
    """
    
    @staticmethod
    async def log_evaluation(
        session_id: str,
        metrics: Dict[str, Any],
        timestamp: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """
        Log evaluation metrics.
        
        Args:
            session_id: Session identifier
            metrics: Evaluation metrics dictionary
            timestamp: Log timestamp
            
        Returns:
            Created evaluation log document
        """
        db = get_db()
        log_entry = {
            "session_id": session_id,
            "metrics": metrics,
            "timestamp": timestamp or datetime.utcnow()
        }
        
        await db.evaluation_logs.insert_one(log_entry)
        return log_entry
