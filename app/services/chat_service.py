"""
Chat service: Core business logic for conversational interactions.
Handles session management, AI integration, and intent detection.
"""
from datetime import datetime
from typing import Dict, Any, List
from app.services.ai_service import ai_service
from app.db.repositories import (
    SessionRepository,
    MessageRepository,
    BotResponseRepository
)
from app.utils.intent_detector import IntentDetector


# System prompt that defines HR assistant behavior
HR_SYSTEM_PROMPT = """You are a professional HR assistant conducting a job interview.
Your responsibilities:
- Maintain a professional and friendly tone
- Ask relevant questions about the candidate's experience and skills
- Provide clear information about job roles and company culture
- Guide candidates through the interview process
- Answer questions about positions, responsibilities, and expectations
- Be concise and focused in your responses

Always respond in a helpful, respectful manner appropriate for a job interview context."""


class ChatService:
    """
    Service layer for chat functionality.
    Orchestrates session management, AI interaction, and message storage.
    """
    
    def __init__(self):
        """Initialize chat service dependencies."""
        self.session_repo = SessionRepository()
        self.message_repo = MessageRepository()
        self.bot_response_repo = BotResponseRepository()
        self.intent_detector = IntentDetector()
        self.context_window = 10  # Number of recent messages to include
    
    async def process_message(
        self,
        session_id: str,
        user_id: str,
        message: str
    ) -> Dict[str, Any]:
        """
        Process a user message and generate a response.
        
        Args:
            session_id: Session identifier
            user_id: User identifier
            message: User message
            
        Returns:
            Dictionary containing response, intent, confidence, etc.
            
        Raises:
            Exception: If processing fails
        """
        try:
            # Step 1: Ensure session exists
            await self._ensure_session_exists(session_id, user_id)
            
            # Step 2: Store user message
            timestamp = datetime.utcnow()
            await self.message_repo.add_message(
                session_id=session_id,
                sender="user",
                message=message,
                timestamp=timestamp
            )
            
            # Step 3: Get conversation history for context
            recent_messages = await self.message_repo.get_recent_messages(
                session_id=session_id,
                count=self.context_window
            )
            
            # Step 4: Prepare messages for AI
            conversation_history = self._format_messages_for_ai(recent_messages)
            
            # Step 5: Generate AI response
            bot_reply = await ai_service.generate_response(
                system_prompt=HR_SYSTEM_PROMPT,
                messages=conversation_history
            )
            
            # Step 6: Detect intent and calculate confidence
            intent = self.intent_detector.detect_intent(message)
            confidence = self.intent_detector.calculate_confidence(message, intent)
            
            # Step 7: Store bot response
            bot_timestamp = datetime.utcnow()
            await self.message_repo.add_message(
                session_id=session_id,
                sender="bot",
                message=bot_reply,
                timestamp=bot_timestamp
            )
            
            # Step 8: Log bot response for analytics
            await self.bot_response_repo.log_response(
                session_id=session_id,
                response=bot_reply,
                intent=intent,
                confidence=confidence,
                timestamp=bot_timestamp
            )
            
            # Step 9: Return response
            return {
                "reply": bot_reply,
                "intent": intent,
                "confidence": confidence,
                "session_id": session_id,
                "timestamp": bot_timestamp.isoformat()
            }
            
        except Exception as e:
            # Handle failures gracefully
            print(f"Chat Service Error: {e}")
            # Return fallback response
            return {
                "reply": "I apologize, but I'm having trouble processing your request right now. Please try again.",
                "intent": "error",
                "confidence": 0.0,
                "session_id": session_id,
                "timestamp": datetime.utcnow().isoformat()
            }
    
    async def get_session_history(self, session_id: str) -> List[Dict[str, Any]]:
        """
        Retrieve complete session history.
        
        Args:
            session_id: Session identifier
            
        Returns:
            List of all messages in chronological order
        """
        messages = await self.message_repo.get_session_messages(session_id)
        return messages
    
    async def _ensure_session_exists(self, session_id: str, user_id: str):
        """
        Create session if it doesn't exist.
        
        Args:
            session_id: Session identifier
            user_id: User identifier
        """
        exists = await self.session_repo.session_exists(session_id)
        if not exists:
            await self.session_repo.create_session(session_id, user_id)
    
    def _format_messages_for_ai(self, messages: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """
        Format database messages for AI API.
        
        Args:
            messages: List of message documents from database
            
        Returns:
            List of messages formatted for AI API
        """
        formatted = []
        for msg in messages:
            role = "user" if msg["sender"] == "user" else "assistant"
            formatted.append({
                "role": role,
                "content": msg["message"]
            })
        return formatted


# Singleton instance
chat_service = ChatService()
