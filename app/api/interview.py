"""
Interview API endpoints.
Handles HTTP requests for AI-powered interview functionality.
"""
from fastapi import APIRouter, HTTPException, Depends, status, File, UploadFile
from fastapi.responses import FileResponse
from typing import Dict, Any
import asyncio
import os

from app.models.interview_schemas import (
    StartInterviewRequest,
    StartInterviewResponse,
    SubmitAnswerRequest,
    SubmitAllAnswersRequest,
    AnswerEvaluationResponse,
    QuestionResponse,
    InterviewReportResponse,
    InterviewSummary
)
from app.services.interview_service import interview_service
from app.services.whisper_service import whisper_service
from app.utils.pdf_generator import pdf_generator
from app.db.interview_repositories import InterviewSummaryRepository
from app.core.security import get_current_user


# Create router
router = APIRouter(
    prefix="/interview",
    tags=["interview"],
    responses={404: {"description": "Not found"}}
)


@router.post("/transcribe")
async def transcribe_audio(
    audio: UploadFile = File(...),
    current_user: Dict = Depends(get_current_user)
):
    """
    Transcribe audio to text using Whisper AI.
    
    Accepts audio in various formats (webm, mp3, wav, m4a, etc.)
    and returns transcribed text.
    
    Args:
        audio: Audio file uploaded from frontend
        current_user: Authenticated user from JWT token
        
    Returns:
        JSON with transcription result
        
    Example Response:
        {
            "text": "This is the transcribed answer",
            "language": "en",
            "duration": 5.2,
            "success": true
        }
    """
    try:
        # Read audio data
        audio_data = await audio.read()
        
        if len(audio_data) == 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Empty audio file"
            )
        
        # Transcribe using Whisper
        result = await whisper_service.transcribe_audio(audio_data, language="en")
        
        if not result.get("success"):
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Transcription failed: {result.get('error', 'Unknown error')}"
            )
        
        return {
            "text": result["text"],
            "language": result["language"],
            "duration": result["duration"],
            "success": True
        }
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error transcribing audio: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Transcription error: {str(e)}"
        )


@router.post("/submit-all", response_model=InterviewSummary)
async def submit_all_answers(
    request: SubmitAllAnswersRequest,
    current_user: Dict = Depends(get_current_user)
):
    """
    Submit all answers at once for batch AI evaluation.
    
    This is more efficient than evaluating each answer individually.
    All answers are sent to Gemini AI in a single request.
    
    Args:
        request: SubmitAllAnswersRequest with all question-answer pairs
        current_user: Authenticated user from JWT token
        
    Returns:
        InterviewSummary with final scores and recommendation
        
    Raises:
        HTTPException: If validation fails or evaluation error occurs
    """
    try:
        # Verify user is the candidate
        if request.candidate_id != current_user["user_id"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Cannot submit answers for another user"
            )
        
        # Submit all answers and get evaluation
        summary = await interview_service.submit_all_answers(
            session_id=request.session_id,
            candidate_id=request.candidate_id,
            answers=request.answers
        )
        
        return summary
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except asyncio.TimeoutError as e:
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail="AI evaluation timed out. The Gemini API took too long to respond. Please try again."
        )
    except Exception as e:
        error_msg = str(e)
        print(f"Error submitting all answers: {error_msg}")
        
        # Check if it's a timeout-related error
        if "timeout" in error_msg.lower() or "timed out" in error_msg.lower():
            raise HTTPException(
                status_code=status.HTTP_504_GATEWAY_TIMEOUT,
                detail=f"AI evaluation timed out: {error_msg}"
            )
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to evaluate answers: {error_msg}"
        )


@router.post("/start", response_model=StartInterviewResponse, status_code=status.HTTP_201_CREATED)
async def start_interview(
    request: StartInterviewRequest,
    current_user: Dict = Depends(get_current_user)
):
    """
    Start a new interview session.
    
    Creates a new interview session for the specified role and returns the first question.
    
    Args:
        request: StartInterviewRequest with candidate_id and role
        current_user: Authenticated user from JWT token
        
    Returns:
        StartInterviewResponse with session info and first question
        
    Raises:
        HTTPException: If role is invalid or server error occurs
    """
    try:
        # Verify user is the candidate
        if request.candidate_id != current_user["user_id"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Cannot start interview for another user"
            )
        
        # Start interview
        response = await interview_service.start_interview(
            candidate_id=request.candidate_id,
            role=request.role
        )
        
        return response
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        print(f"Error starting interview: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to start interview"
        )


@router.post("/answer", response_model=AnswerEvaluationResponse)
async def submit_answer(
    request: SubmitAnswerRequest,
    current_user: Dict = Depends(get_current_user)
):
    """
    Submit an answer to the current interview question.
    
    Evaluates the candidate's answer using AI and returns feedback.
    
    Args:
        request: SubmitAnswerRequest with session_id, candidate_id, and answer
        current_user: Authenticated user from JWT token
        
    Returns:
        AnswerEvaluationResponse with score, feedback, and next question status
        
    Raises:
        HTTPException: If session invalid or evaluation fails
    """
    try:
        # Verify user is the candidate
        if request.candidate_id != current_user["user_id"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Cannot submit answer for another user"
            )
        
        # Submit and evaluate answer
        response = await interview_service.submit_answer(
            session_id=request.session_id,
            candidate_id=request.candidate_id,
            answer=request.answer
        )
        
        return response
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        print(f"Error submitting answer: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to submit answer"
        )


@router.get("/next-question/{session_id}", response_model=QuestionResponse)
async def get_next_question(
    session_id: str,
    current_user: Dict = Depends(get_current_user)
):
    """
    Get the next question in the interview.
    
    Args:
        session_id: Interview session ID
        current_user: Authenticated user from JWT token
        
    Returns:
        QuestionResponse with the next question
        
    Raises:
        HTTPException: If no more questions or session invalid
    """
    try:
        # Get next question
        question = await interview_service.get_next_question(session_id)
        
        if question is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No more questions available. Complete the interview."
            )
        
        return question
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error getting next question: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get next question"
        )


@router.post("/complete/{session_id}", response_model=InterviewSummary)
async def complete_interview(
    session_id: str,
    current_user: Dict = Depends(get_current_user)
):
    """
    Complete the interview and generate final evaluation.
    
    Calculates final scores, generates AI recommendation, and creates summary.
    
    Args:
        session_id: Interview session ID
        current_user: Authenticated user from JWT token
        
    Returns:
        InterviewSummary with final scores and recommendation
        
    Raises:
        HTTPException: If interview cannot be completed
    """
    try:
        # Complete interview and get summary
        summary = await interview_service.complete_interview(session_id)
        
        return summary
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        print(f"Error completing interview: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to complete interview"
        )


@router.get("/report/{session_id}", response_model=InterviewReportResponse)
async def get_interview_report(
    session_id: str,
    generate_pdf: bool = True,
    current_user: Dict = Depends(get_current_user)
):
    """
    Get complete interview report with optional PDF generation.
    
    Returns detailed interview report including all questions, answers, scores,
    and optionally generates a PDF report.
    
    Args:
        session_id: Interview session ID
        generate_pdf: Whether to generate PDF report (default: True)
        current_user: Authenticated user from JWT token
        
    Returns:
        InterviewReportResponse with summary, Q&A details, and PDF path
        
    Raises:
        HTTPException: If report cannot be generated
    """
    try:
        # Get interview report
        report = await interview_service.get_interview_report(session_id)
        
        # Generate PDF if requested and not already generated
        pdf_path = report.get("report_pdf_path")
        
        if generate_pdf and not pdf_path:
            # Generate PDF
            summary_dict = report["summary"].model_dump() if hasattr(report["summary"], "model_dump") else report["summary"].dict()
            pdf_path = pdf_generator.generate_report(
                session_id=session_id,
                summary=summary_dict,
                questions_and_answers=report["questions_and_answers"]
            )
            
            # Update summary with PDF path
            summary_repo = InterviewSummaryRepository()
            await summary_repo.update_report_path(session_id, pdf_path)
            
            report["report_pdf_path"] = pdf_path
        
        return InterviewReportResponse(**report)
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        print(f"Error generating report: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate interview report"
        )


@router.get("/report/download/{session_id}")
async def download_report(
    session_id: str,
    current_user: Dict = Depends(get_current_user)
):
    """
    Download the generated PDF report directly.
    
    Args:
        session_id: Interview session ID
        current_user: Authenticated user from JWT token
        
    Returns:
        FileResponse with the PDF file
    """
    try:
        summary_repo = InterviewSummaryRepository()
        summary = await summary_repo.get_summary(session_id)
        if not summary:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Interview summary not found. Complete the interview first."
            )
        
        pdf_path = summary.get("report_path")
        if not pdf_path or not os.path.exists(pdf_path):
            # Generate PDF
            report = await interview_service.get_interview_report(session_id)
            summary_dict = report["summary"].model_dump() if hasattr(report["summary"], "model_dump") else report["summary"].dict()
            pdf_path = pdf_generator.generate_report(
                session_id=session_id,
                summary=summary_dict,
                questions_and_answers=report["questions_and_answers"]
            )
            await summary_repo.update_report_path(session_id, pdf_path)
        
        filename = os.path.basename(pdf_path)
        return FileResponse(
            pdf_path,
            media_type="application/pdf",
            filename=filename
        )
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error downloading report: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to download report: {str(e)}"
        )


@router.get("/available-roles")
async def get_available_roles(current_user: Dict = Depends(get_current_user)):
    """
    Get list of available interview roles.
    
    Args:
        current_user: Authenticated user from JWT token
        
    Returns:
        Dictionary with list of available roles
    """
    from app.data.question_bank import get_available_roles
    
    roles = get_available_roles()
    
    return {
        "roles": roles,
        "count": len(roles),
        "role_display_names": {
            role: role.replace('_', ' ').title()
            for role in roles
        }
    }
