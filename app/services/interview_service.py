"""
Interview Service: Core business logic for AI-powered HR interviews.
Orchestrates interview flow, question serving, answer evaluation, and final assessment.
"""
from datetime import datetime
from typing import Dict, Any, List, Optional
import uuid

from app.data.question_bank import get_questions_for_role, get_available_roles
from app.services.ai_service import ai_service
from app.db.interview_repositories import (
    InterviewSessionRepository,
    InterviewLogRepository,
    InterviewSummaryRepository
)
from app.models.interview_schemas import (
    InterviewStatus,
    QuestionResponse,
    AnswerEvaluationResponse,
    InterviewSummary,
    StartInterviewResponse
)


class InterviewService:
    """
    Service layer for interview functionality.
    Manages interview lifecycle from start to completion and report generation.
    """
    
    def __init__(self):
        """Initialize interview service dependencies."""
        self.session_repo = InterviewSessionRepository()
        self.log_repo = InterviewLogRepository()
        self.summary_repo = InterviewSummaryRepository()
    
    async def start_interview(
        self,
        candidate_id: str,
        role: str
    ) -> StartInterviewResponse:
        """
        Start a new interview session for a candidate.
        
        Args:
            candidate_id: Candidate user ID
            role: Role to interview for
            
        Returns:
            StartInterviewResponse with session info and first question
            
        Raises:
            ValueError: If role is invalid
        """
        # Validate role
        if role not in get_available_roles():
            raise ValueError(f"Invalid role: {role}. Available roles: {get_available_roles()}")
        
        # Generate unique session ID
        session_id = str(uuid.uuid4())
        
        # Create interview session
        await self.session_repo.create_session(
            session_id=session_id,
            candidate_id=candidate_id,
            role=role
        )
        
        # Get questions for this role
        questions = get_questions_for_role(role)
        
        # Prepare all questions for frontend
        all_questions_response = []
        for idx, q in enumerate(questions):
            all_questions_response.append({
                "question_id": q["question_id"],
                "question_number": idx + 1,
                "question_type": q["type"],
                "question": q["question"],
                "expected_points": q["expected_points"]
            })
        
        # Get first question for backward compatibility
        first_question = questions[0]
        
        # Prepare response
        question_response = QuestionResponse(
            session_id=session_id,
            question_id=first_question["question_id"],
            question_number=1,
            total_questions=len(questions),
            question_type=first_question["type"],
            question=first_question["question"],
            is_last_question=len(questions) == 1
        )
        
        return StartInterviewResponse(
            session_id=session_id,
            role=role,
            total_questions=len(questions),
            message=f"Welcome to your {role.replace('_', ' ').title()} interview. Let's begin!",
            first_question=question_response,
            all_questions=all_questions_response  # Add all questions
        )
    
    async def submit_answer(
        self,
        session_id: str,
        candidate_id: str,
        answer: str
    ) -> AnswerEvaluationResponse:
        """
        Submit and evaluate a candidate's answer.
        
        Args:
            session_id: Interview session ID
            candidate_id: Candidate user ID
            answer: Candidate's answer
            
        Returns:
            AnswerEvaluationResponse with evaluation and next question info
            
        Raises:
            ValueError: If session not found or invalid
        """
        # Get session
        session = await self.session_repo.get_session(session_id)
        if not session:
            raise ValueError(f"Interview session not found: {session_id}")
        
        # Verify candidate
        if session["candidate_id"] != candidate_id:
            raise ValueError("Candidate ID mismatch")
        
        # Check session status
        if session["status"] != InterviewStatus.ONGOING:
            raise ValueError(f"Interview session is not active: {session['status']}")
        
        # Get questions for this role
        questions = get_questions_for_role(session["role"])
        current_index = session["current_question_index"]
        
        if current_index >= len(questions):
            raise ValueError("No more questions available")
        
        # Get current question
        current_question = questions[current_index]
        
        # Evaluate answer using AI
        evaluation = await ai_service.evaluate_answer(
            question=current_question["question"],
            expected_points=current_question["expected_points"],
            candidate_answer=answer,
            question_type=current_question["type"]
        )
        
        # Log the question and answer
        await self.log_repo.log_question_answer(
            session_id=session_id,
            role=session["role"],
            question_id=current_question["question_id"],
            question_type=current_question["type"],
            question=current_question["question"],
            candidate_answer=answer,
            ai_score=evaluation["score"],
            communication_score=evaluation["communication_score"],
            strengths=evaluation["strengths"],
            improvements=evaluation["improvements"]
        )
        
        # Update session to next question
        next_index = current_index + 1
        await self.session_repo.update_question_index(session_id, next_index)
        
        # Check if there are more questions
        next_question_available = next_index < len(questions)
        
        return AnswerEvaluationResponse(
            session_id=session_id,
            question_id=current_question["question_id"],
            score=evaluation["score"],
            communication_score=evaluation["communication_score"],
            strengths=evaluation["strengths"],
            improvements=evaluation["improvements"],
            next_question_available=next_question_available
        )
    
    async def get_next_question(self, session_id: str) -> Optional[QuestionResponse]:
        """
        Get the next question for an interview session.
        
        Args:
            session_id: Interview session ID
            
        Returns:
            QuestionResponse or None if no more questions
            
        Raises:
            ValueError: If session not found
        """
        # Get session
        session = await self.session_repo.get_session(session_id)
        if not session:
            raise ValueError(f"Interview session not found: {session_id}")
        
        # Get questions for this role
        questions = get_questions_for_role(session["role"])
        current_index = session["current_question_index"]
        
        # Check if there are more questions
        if current_index >= len(questions):
            return None
        
        # Get current question
        question = questions[current_index]
        
        return QuestionResponse(
            session_id=session_id,
            question_id=question["question_id"],
            question_number=current_index + 1,
            total_questions=len(questions),
            question_type=question["type"],
            question=question["question"],
            is_last_question=(current_index + 1) == len(questions)
        )
    
    async def complete_interview(self, session_id: str) -> InterviewSummary:
        """
        Complete an interview and generate final evaluation.
        
        Args:
            session_id: Interview session ID
            
        Returns:
            InterviewSummary with final scores and recommendation
            
        Raises:
            ValueError: If session not found or already completed
        """
        # Get session
        session = await self.session_repo.get_session(session_id)
        if not session:
            raise ValueError(f"Interview session not found: {session_id}")
        
        if session["status"] == InterviewStatus.COMPLETED:
            # If already completed, return existing summary
            existing_summary = await self.summary_repo.get_summary(session_id)
            if existing_summary:
                return self._format_summary_response(existing_summary)
        
        # Get all interview logs
        logs = await self.log_repo.get_session_logs(session_id)
        
        if not logs:
            raise ValueError("No answers found for this interview session")
        
        # Calculate scores by type
        technical_logs = [log for log in logs if log["question_type"] == "TECHNICAL"]
        behavioral_logs = [log for log in logs if log["question_type"] == "BEHAVIORAL"]
        
        technical_avg = sum(log["ai_score"] for log in technical_logs) / len(technical_logs) if technical_logs else 0
        behavioral_avg = sum(log["ai_score"] for log in behavioral_logs) / len(behavioral_logs) if behavioral_logs else 0
        communication_avg = sum(log["communication_score"] for log in logs) / len(logs)
        
        # Generate final evaluation using AI
        final_eval = await ai_service.generate_final_evaluation(
            role=session["role"],
            interview_logs=logs,
            technical_avg=technical_avg,
            behavioral_avg=behavioral_avg,
            communication_avg=communication_avg
        )
        
        # Mark session as completed
        await self.session_repo.complete_session(session_id)
        
        # Create summary document
        summary_doc = await self.summary_repo.create_summary(
            session_id=session_id,
            candidate_id=session["candidate_id"],
            role=session["role"],
            overall_score=final_eval["overall_score"],
            technical_score=technical_avg,
            behavioral_score=behavioral_avg,
            communication_score=communication_avg,
            recommendation=final_eval["recommendation"],
            confidence_percentage=final_eval["confidence_percentage"],
            summary_text=final_eval["summary"],
            total_questions=len(logs),
            started_at=session["started_at"],
            ended_at=datetime.utcnow()
        )
        
        return self._format_summary_response(summary_doc)
    
    async def get_interview_report(self, session_id: str) -> Dict[str, Any]:
        """
        Get complete interview report with all details.
        
        Args:
            session_id: Interview session ID
            
        Returns:
            Dictionary with summary and detailed Q&A logs
            
        Raises:
            ValueError: If session not found or not completed
        """
        # Check if summary exists
        summary = await self.summary_repo.get_summary(session_id)
        if not summary:
            raise ValueError("Interview not completed yet. Complete the interview first.")
        
        # Get all logs
        logs = await self.log_repo.get_session_logs(session_id)
        
        # Format Q&A for report
        questions_and_answers = []
        for log in logs:
            questions_and_answers.append({
                "question_id": log["question_id"],
                "question_type": log["question_type"],
                "question": log["question"],
                "answer": log["candidate_answer"],
                "score": log["ai_score"],
                "communication_score": log["communication_score"],
                "strengths": log["strengths"],
                "improvements": log["improvements"]
            })
        
        return {
            "session_id": session_id,
            "summary": self._format_summary_response(summary),
            "report_pdf_path": summary.get("report_path"),
            "questions_and_answers": questions_and_answers
        }
    
    def _format_summary_response(self, summary_doc: Dict[str, Any]) -> InterviewSummary:
        """Format summary document as InterviewSummary response."""
        return InterviewSummary(
            session_id=summary_doc["session_id"],
            candidate_id=summary_doc["candidate_id"],
            role=summary_doc["role"],
            overall_score=summary_doc["overall_score"],
            technical_score=summary_doc["technical_score"],
            behavioral_score=summary_doc["behavioral_score"],
            communication_score=summary_doc["communication_score"],
            recommendation=summary_doc["recommendation"],
            confidence_percentage=summary_doc["confidence_percentage"],
            summary_text=summary_doc["summary_text"],
            total_questions=summary_doc["total_questions"],
            started_at=summary_doc["started_at"].isoformat(),
            ended_at=summary_doc["ended_at"].isoformat()
        )
    
    async def submit_all_answers(
        self,
        session_id: str,
        candidate_id: str,
        answers: List[Dict[str, Any]]
    ) -> InterviewSummary:
        """
        Submit all answers at once and evaluate them in batch.
        
        Args:
            session_id: Interview session ID
            candidate_id: Candidate user ID
            answers: List of all question-answer pairs
            
        Returns:
            InterviewSummary with final evaluation
            
        Raises:
            ValueError: If session not found or validation fails
        """
        # Get session
        session = await self.session_repo.get_session(session_id)
        if not session:
            raise ValueError(f"Interview session not found: {session_id}")
        
        # Verify candidate
        if session["candidate_id"] != candidate_id:
            raise ValueError("Candidate ID mismatch")
        
        # Check session status
        if session["status"] != InterviewStatus.ONGOING:
            raise ValueError(f"Interview session is not active: {session['status']}")
        
        # Prepare all Q&A for batch AI evaluation (DO NOT log with placeholder scores)
        qa_pairs = []
        for answer_data in answers:
            qa_pairs.append({
                "question_id": answer_data["question_id"],
                "question_type": answer_data["question_type"],
                "question": answer_data["question"],
                "answer": answer_data["answer"],
                "expected_points": answer_data.get("expected_points", [])
            })
        
        # Call AI service for batch evaluation
        print(f"[Interview Service] Starting batch AI evaluation for {len(qa_pairs)} questions...")
        batch_evaluation = await ai_service.evaluate_all_answers_batch(
            role=session["role"],
            qa_pairs=qa_pairs
        )
        print(f"[Interview Service] Batch evaluation completed successfully")
        
        # Log answers with actual AI evaluation scores (NOT placeholder scores)
        for idx, answer_data in enumerate(answers):
            eval_result = batch_evaluation["evaluations"][idx]
            
            # Log the question and answer with ACTUAL scores from Gemini
            await self.log_repo.log_question_answer(
                session_id=session_id,
                role=session["role"],
                question_id=answer_data["question_id"],
                question_type=answer_data["question_type"],
                question=answer_data["question"],
                candidate_answer=answer_data["answer"],
                ai_score=eval_result["score"],
                communication_score=eval_result["communication_score"],
                strengths=eval_result["strengths"],
                improvements=eval_result["improvements"]
            )
            print(f"[Interview Service] Logged Q{idx+1} with score: {eval_result['score']}")
        
        # Mark session as completed
        await self.session_repo.complete_session(session_id)
        
        # Create summary document
        summary_doc = await self.summary_repo.create_summary(
            session_id=session_id,
            candidate_id=session["candidate_id"],
            role=session["role"],
            overall_score=batch_evaluation["overall_score"],
            technical_score=batch_evaluation["technical_score"],
            behavioral_score=batch_evaluation["behavioral_score"],
            communication_score=batch_evaluation["communication_score"],
            recommendation=batch_evaluation["recommendation"],
            confidence_percentage=batch_evaluation["confidence_percentage"],
            summary_text=batch_evaluation["summary"],
            total_questions=len(answers),
            started_at=session["started_at"],
            ended_at=datetime.utcnow()
        )
        
        return self._format_summary_response(summary_doc)


# Singleton instance
interview_service = InterviewService()
