"""
Quick test script to verify interview system components.
Run this to check if all imports and basic functionality work.
"""
import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))


async def test_imports():
    """Test that all new modules can be imported."""
    print("🧪 Testing imports...")
    
    try:
        from app.data.question_bank import get_available_roles, get_questions_for_role
        print("✅ question_bank imported successfully")
        
        from app.models.interview_schemas import (
            StartInterviewRequest,
            InterviewSummary,
            QuestionResponse
        )
        print("✅ interview_schemas imported successfully")
        
        from app.db.interview_repositories import (
            InterviewSessionRepository,
            InterviewLogRepository,
            InterviewSummaryRepository
        )
        print("✅ interview_repositories imported successfully")
        
        from app.services.interview_service import interview_service
        print("✅ interview_service imported successfully")
        
        from app.services.ai_service import ai_service
        print("✅ ai_service (extended) imported successfully")
        
        from app.utils.pdf_generator import pdf_generator
        print("✅ pdf_generator imported successfully")
        
        from app.api.interview import router
        print("✅ interview API router imported successfully")
        
        return True
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False


async def test_question_bank():
    """Test question bank functionality."""
    print("\n🧪 Testing question bank...")
    
    try:
        from app.data.question_bank import get_available_roles, get_questions_for_role
        
        roles = get_available_roles()
        print(f"✅ Found {len(roles)} roles: {roles}")
        
        for role in roles:
            questions = get_questions_for_role(role)
            technical = [q for q in questions if q["type"] == "TECHNICAL"]
            behavioral = [q for q in questions if q["type"] == "BEHAVIORAL"]
            
            print(f"   {role}: {len(technical)} technical + {len(behavioral)} behavioral = {len(questions)} total")
            
            if len(technical) != 10:
                print(f"   ⚠️  Warning: Expected 10 technical questions, got {len(technical)}")
            if len(behavioral) != 5:
                print(f"   ⚠️  Warning: Expected 5 behavioral questions, got {len(behavioral)}")
        
        return True
    except Exception as e:
        print(f"❌ Question bank test failed: {e}")
        return False


async def test_pdf_generator():
    """Test PDF generator initialization."""
    print("\n🧪 Testing PDF generator...")
    
    try:
        from app.utils.pdf_generator import pdf_generator
        import os
        
        # Check if reports directory exists or can be created
        if os.path.exists("reports"):
            print("✅ Reports directory exists")
        else:
            print("ℹ️  Reports directory will be created on first PDF generation")
        
        print("✅ PDF generator initialized successfully")
        return True
    except Exception as e:
        print(f"❌ PDF generator test failed: {e}")
        return False


async def test_schemas():
    """Test Pydantic schemas."""
    print("\n🧪 Testing Pydantic schemas...")
    
    try:
        from app.models.interview_schemas import (
            StartInterviewRequest,
            SubmitAnswerRequest,
            QuestionResponse
        )
        
        # Test StartInterviewRequest
        req = StartInterviewRequest(
            candidate_id="test_user",
            role="backend_engineer"
        )
        print(f"✅ StartInterviewRequest validated: {req.role}")
        
        # Test SubmitAnswerRequest
        ans_req = SubmitAnswerRequest(
            session_id="test-session-123",
            candidate_id="test_user",
            answer="This is a test answer"
        )
        print(f"✅ SubmitAnswerRequest validated")
        
        # Test QuestionResponse
        q_resp = QuestionResponse(
            session_id="test-session-123",
            question_id=1,
            question_number=1,
            total_questions=15,
            question_type="TECHNICAL",
            question="Test question?",
            is_last_question=False
        )
        print(f"✅ QuestionResponse validated")
        
        return True
    except Exception as e:
        print(f"❌ Schema test failed: {e}")
        return False


async def main():
    """Run all tests."""
    print("=" * 60)
    print("🚀 Interview System Component Tests")
    print("=" * 60)
    
    results = []
    
    results.append(await test_imports())
    results.append(await test_question_bank())
    results.append(await test_pdf_generator())
    results.append(await test_schemas())
    
    print("\n" + "=" * 60)
    if all(results):
        print("✅ All tests passed! Interview system is ready.")
        print("\n📝 Next steps:")
        print("   1. Start the server: python -m app.main")
        print("   2. Visit API docs: http://localhost:8000/docs")
        print("   3. Test interview endpoints with JWT authentication")
    else:
        print("❌ Some tests failed. Please check the errors above.")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
