"""
Repository pattern for interview-related database operations.
Handles interview sessions, logs, and summaries in MongoDB.
"""
from datetime import datetime
from typing import List, Optional, Dict, Any
from app.db.mongodb import get_db
from app.models.interview_schemas import InterviewStatus


class InterviewSessionRepository:
    """
    Repository for interview session management.
    Handles CRUD operations for interview_sessions collection.
    """
    
    @staticmethod
    async def create_session(
        session_id: str,
        candidate_id: str,
        role: str
    ) -> Dict[str, Any]:
        """
        Create a new interview session.
        
        Args:
            session_id: Unique session identifier
            candidate_id: Candidate user ID
            role: Role being interviewed for
            
        Returns:
            Created session document
        """
        db = get_db()
        session = {
            "session_id": session_id,
            "candidate_id": candidate_id,
            "role": role,
            "current_question_index": 0,
            "status": InterviewStatus.ONGOING,
            "started_at": datetime.utcnow(),
            "ended_at": None
        }
        
        await db.interview_sessions.insert_one(session)
        return session
    
    @staticmethod
    async def get_session(session_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve an interview session by ID.
        
        Args:
            session_id: Session identifier
            
        Returns:
            Session document or None
        """
        db = get_db()
        return await db.interview_sessions.find_one({"session_id": session_id})
    
    @staticmethod
    async def update_question_index(session_id: str, new_index: int) -> bool:
        """
        Update the current question index for a session.
        
        Args:
            session_id: Session identifier
            new_index: New question index
            
        Returns:
            True if updated successfully
        """
        db = get_db()
        result = await db.interview_sessions.update_one(
            {"session_id": session_id},
            {"$set": {"current_question_index": new_index}}
        )
        return result.modified_count > 0
    
    @staticmethod
    async def complete_session(session_id: str) -> bool:
        """
        Mark an interview session as completed.
        
        Args:
            session_id: Session identifier
            
        Returns:
            True if updated successfully
        """
        db = get_db()
        result = await db.interview_sessions.update_one(
            {"session_id": session_id},
            {
                "$set": {
                    "status": InterviewStatus.COMPLETED,
                    "ended_at": datetime.utcnow()
                }
            }
        )
        return result.modified_count > 0
    
    @staticmethod
    async def session_exists(session_id: str) -> bool:
        """
        Check if an interview session exists.
        
        Args:
            session_id: Session identifier
            
        Returns:
            True if session exists
        """
        db = get_db()
        count = await db.interview_sessions.count_documents({"session_id": session_id})
        return count > 0


class InterviewLogRepository:
    """
    Repository for interview question/answer logs.
    Handles CRUD operations for interview_logs collection.
    """
    
    @staticmethod
    async def log_question_answer(
        session_id: str,
        role: str,
        question_id: int,
        question_type: str,
        question: str,
        candidate_answer: str,
        ai_score: float,
        communication_score: float,
        strengths: List[str],
        improvements: List[str]
    ) -> Dict[str, Any]:
        """
        Log a question-answer pair with evaluation.
        
        Args:
            session_id: Interview session ID
            role: Role being interviewed for
            question_id: Question identifier
            question_type: Type of question (TECHNICAL/BEHAVIORAL)
            question: The question text
            candidate_answer: Candidate's answer
            ai_score: AI-evaluated score (0-100)
            communication_score: Communication quality score (0-100)
            strengths: List of identified strengths
            improvements: List of areas for improvement
            
        Returns:
            Created log document
        """
        db = get_db()
        log_entry = {
            "session_id": session_id,
            "role": role,
            "question_id": question_id,
            "question_type": question_type,
            "question": question,
            "candidate_answer": candidate_answer,
            "ai_score": ai_score,
            "communication_score": communication_score,
            "strengths": strengths,
            "improvements": improvements,
            "timestamp": datetime.utcnow()
        }
        
        await db.interview_logs.insert_one(log_entry)
        return log_entry
    
    @staticmethod
    async def get_session_logs(session_id: str) -> List[Dict[str, Any]]:
        """
        Retrieve all logs for an interview session.
        
        Args:
            session_id: Session identifier
            
        Returns:
            List of log documents ordered by timestamp
        """
        db = get_db()
        cursor = db.interview_logs.find({"session_id": session_id}).sort("timestamp", 1)
        return await cursor.to_list(length=None)
    
    @staticmethod
    async def get_logs_by_type(session_id: str, question_type: str) -> List[Dict[str, Any]]:
        """
        Get logs filtered by question type.
        
        Args:
            session_id: Session identifier
            question_type: Type of question (TECHNICAL/BEHAVIORAL)
            
        Returns:
            List of filtered log documents
        """
        db = get_db()
        cursor = db.interview_logs.find({
            "session_id": session_id,
            "question_type": question_type
        }).sort("timestamp", 1)
        return await cursor.to_list(length=None)
    
    @staticmethod
    async def count_answered_questions(session_id: str) -> int:
        """
        Count how many questions have been answered.
        
        Args:
            session_id: Session identifier
            
        Returns:
            Number of answered questions
        """
        db = get_db()
        return await db.interview_logs.count_documents({"session_id": session_id})
    
    @staticmethod
    async def update_log_scores(
        session_id: str,
        question_id: int,
        ai_score: float,
        communication_score: float,
        strengths: List[str],
        improvements: List[str]
    ) -> bool:
        """
        Update scores for a logged question-answer pair.
        
        Used for batch evaluation where logs are created first with placeholder scores,
        then updated with actual AI evaluation results.
        
        Args:
            session_id: Interview session ID
            question_id: Question identifier
            ai_score: AI-evaluated score (0-100)
            communication_score: Communication quality score (0-100)
            strengths: List of identified strengths
            improvements: List of areas for improvement
            
        Returns:
            True if updated successfully
        """
        db = get_db()
        result = await db.interview_logs.update_one(
            {"session_id": session_id, "question_id": question_id},
            {
                "$set": {
                    "ai_score": ai_score,
                    "communication_score": communication_score,
                    "strengths": strengths,
                    "improvements": improvements
                }
            }
        )
        return result.modified_count > 0


class InterviewSummaryRepository:
    """
    Repository for interview summary and final evaluation.
    Handles CRUD operations for interview_summary collection.
    """
    
    @staticmethod
    async def create_summary(
        session_id: str,
        candidate_id: str,
        role: str,
        overall_score: float,
        technical_score: float,
        behavioral_score: float,
        communication_score: float,
        recommendation: str,
        confidence_percentage: float,
        summary_text: str,
        total_questions: int,
        started_at: datetime,
        ended_at: datetime,
        report_path: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Create interview summary document.
        
        Args:
            session_id: Interview session ID
            candidate_id: Candidate user ID
            role: Role interviewed for
            overall_score: Overall score (0-100)
            technical_score: Technical questions score
            behavioral_score: Behavioral questions score
            communication_score: Communication score
            recommendation: Hiring recommendation
            confidence_percentage: Confidence in recommendation
            summary_text: Executive summary
            total_questions: Total questions answered
            started_at: Interview start time
            ended_at: Interview end time
            report_path: Path to PDF report (optional)
            
        Returns:
            Created summary document
        """
        db = get_db()
        summary = {
            "session_id": session_id,
            "candidate_id": candidate_id,
            "role": role,
            "overall_score": overall_score,
            "technical_score": technical_score,
            "behavioral_score": behavioral_score,
            "communication_score": communication_score,
            "recommendation": recommendation,
            "confidence_percentage": confidence_percentage,
            "summary_text": summary_text,
            "total_questions": total_questions,
            "started_at": started_at,
            "ended_at": ended_at,
            "report_path": report_path,
            "created_at": datetime.utcnow()
        }
        
        await db.interview_summary.insert_one(summary)
        return summary
    
    @staticmethod
    async def get_summary(session_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve interview summary by session ID.
        
        Args:
            session_id: Session identifier
            
        Returns:
            Summary document or None
        """
        db = get_db()
        return await db.interview_summary.find_one({"session_id": session_id})
    
    @staticmethod
    async def update_report_path(session_id: str, report_path: str) -> bool:
        """
        Update the PDF report path for a summary.
        
        Args:
            session_id: Session identifier
            report_path: Path to generated PDF
            
        Returns:
            True if updated successfully
        """
        db = get_db()
        result = await db.interview_summary.update_one(
            {"session_id": session_id},
            {"$set": {"report_path": report_path}}
        )
        return result.modified_count > 0
    
    @staticmethod
    async def summary_exists(session_id: str) -> bool:
        """
        Check if a summary exists for a session.
        
        Args:
            session_id: Session identifier
            
        Returns:
            True if summary exists
        """
        db = get_db()
        count = await db.interview_summary.count_documents({"session_id": session_id})
        return count > 0
