"""
Pydantic models for interview-related request/response validation.
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from datetime import datetime
from enum import Enum


class InterviewStatus(str, Enum):
    """Interview session status."""
    ONGOING = "ONGOING"
    COMPLETED = "COMPLETED"
    ABANDONED = "ABANDONED"


class QuestionTypeEnum(str, Enum):
    """Question type enumeration."""
    TECHNICAL = "TECHNICAL"
    BEHAVIORAL = "BEHAVIORAL"


class HiringRecommendation(str, Enum):
    """Final hiring recommendation."""
    STRONG_HIRE = "Strong Hire"
    HIRE = "Hire"
    NO_HIRE = "No Hire"
    STRONG_NO_HIRE = "Strong No Hire"


# ==================== REQUEST MODELS ====================

class StartInterviewRequest(BaseModel):
    """Request to start a new interview session."""
    candidate_id: str = Field(..., description="Candidate user ID")
    role: str = Field(..., description="Role to interview for (e.g., 'backend_engineer')")


class SubmitAnswerRequest(BaseModel):
    """Request to submit an answer to a question."""
    session_id: str = Field(..., description="Interview session ID")
    candidate_id: str = Field(..., description="Candidate user ID")
    answer: str = Field(..., description="Candidate's answer", min_length=1)


class SubmitAllAnswersRequest(BaseModel):
    """Request to submit all answers at once for batch evaluation."""
    session_id: str = Field(..., description="Interview session ID")
    candidate_id: str = Field(..., description="Candidate user ID")
    answers: List[Dict] = Field(..., description="List of all question-answer pairs")


# ==================== RESPONSE MODELS ====================

class QuestionResponse(BaseModel):
    """Response containing a single interview question."""
    session_id: str = Field(..., description="Interview session ID")
    question_id: int = Field(..., description="Question identifier")
    question_number: int = Field(..., description="Question number (1-indexed)")
    total_questions: int = Field(..., description="Total number of questions")
    question_type: str = Field(..., description="Type of question")
    question: str = Field(..., description="The question text")
    is_last_question: bool = Field(..., description="Whether this is the last question")


class AnswerEvaluationResponse(BaseModel):
    """Response after evaluating an answer."""
    session_id: str = Field(..., description="Interview session ID")
    question_id: int = Field(..., description="Question that was answered")
    score: float = Field(..., description="Score for this answer (0-100)", ge=0.0, le=100.0)
    communication_score: float = Field(..., description="Communication quality score (0-100)", ge=0.0, le=100.0)
    strengths: List[str] = Field(..., description="Identified strengths in the answer")
    improvements: List[str] = Field(..., description="Areas for improvement")
    next_question_available: bool = Field(..., description="Whether there's a next question")


class InterviewSummary(BaseModel):
    """Summary of completed interview."""
    session_id: str = Field(..., description="Interview session ID")
    candidate_id: str = Field(..., description="Candidate user ID")
    role: str = Field(..., description="Role interviewed for")
    overall_score: float = Field(..., description="Overall score (0-100)", ge=0.0, le=100.0)
    technical_score: float = Field(..., description="Technical questions score", ge=0.0, le=100.0)
    behavioral_score: float = Field(..., description="Behavioral questions score", ge=0.0, le=100.0)
    communication_score: float = Field(..., description="Communication score", ge=0.0, le=100.0)
    recommendation: str = Field(..., description="Hiring recommendation")
    confidence_percentage: float = Field(..., description="Confidence in recommendation", ge=0.0, le=100.0)
    summary_text: str = Field(..., description="Executive summary")
    total_questions: int = Field(..., description="Total questions answered")
    started_at: str = Field(..., description="Interview start time (ISO-8601)")
    ended_at: str = Field(..., description="Interview end time (ISO-8601)")


class InterviewReportResponse(BaseModel):
    """Response containing interview report details."""
    session_id: str = Field(..., description="Interview session ID")
    summary: InterviewSummary = Field(..., description="Interview summary")
    report_pdf_path: Optional[str] = Field(None, description="Path to generated PDF report")
    questions_and_answers: List[Dict] = Field(..., description="All questions and answers with scores")


class StartInterviewResponse(BaseModel):
    """Response when starting an interview."""
    session_id: str = Field(..., description="Created interview session ID")
    role: str = Field(..., description="Role for the interview")
    total_questions: int = Field(..., description="Total number of questions")
    message: str = Field(..., description="Welcome message")
    first_question: QuestionResponse = Field(..., description="First interview question")
    all_questions: List[Dict] = Field(..., description="All interview questions for frontend")


# ==================== INTERNAL DATA MODELS ====================

class QuestionLog(BaseModel):
    """Internal model for question log in database."""
    session_id: str
    role: str
    question_id: int
    question_type: str
    question: str
    candidate_answer: str
    ai_score: float
    communication_score: float
    strengths: List[str]
    improvements: List[str]
    timestamp: datetime
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class InterviewSessionModel(BaseModel):
    """Internal model for interview session."""
    session_id: str
    candidate_id: str
    role: str
    current_question_index: int
    status: InterviewStatus
    started_at: datetime
    ended_at: Optional[datetime] = None
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
