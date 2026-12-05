# AI-Powered HR Interview System - Implementation Guide

## 🎯 Overview

This document describes the **AI-powered interview extension** added to the existing FastAPI backend. The system conducts structured technical and behavioral interviews, evaluates candidate responses using Gemini AI, and generates comprehensive PDF reports.

---

## 🏗️ Architecture

### New Components Added

```
app/
├── data/
│   └── question_bank.py          # Predefined questions for 5 roles
├── services/
│   ├── interview_service.py      # Interview orchestration logic
│   └── ai_service.py             # Extended with evaluation methods
├── db/
│   └── interview_repositories.py # Interview database operations
├── models/
│   └── interview_schemas.py      # Pydantic models for interviews
├── api/
│   └── interview.py              # Interview REST endpoints
└── utils/
    └── pdf_generator.py          # PDF report generation
```

### Database Collections

**MongoDB Collections Created:**

1. **interview_sessions**
   - Tracks active/completed interview sessions
   - Fields: session_id, candidate_id, role, current_question_index, status, started_at, ended_at

2. **interview_logs**
   - Stores each question-answer pair with evaluation
   - Fields: session_id, role, question_id, question_type, question, candidate_answer, ai_score, communication_score, strengths, improvements, timestamp

3. **interview_summary**
   - Final interview evaluation and recommendation
   - Fields: session_id, candidate_id, role, overall_score, technical_score, behavioral_score, communication_score, recommendation, confidence_percentage, summary_text, total_questions, started_at, ended_at, report_path

---

## 📋 Available Roles

The system supports **5 engineering roles**, each with **10 technical + 5 behavioral questions**:

1. **backend_engineer** - Backend Engineering
2. **frontend_engineer** - Frontend Engineering
3. **fullstack_engineer** - Full Stack Engineering
4. **data_scientist** - Data Science
5. **ml_engineer** - Machine Learning Engineering

---

## 🔄 Interview Flow

### Step-by-Step Process

```
1. START INTERVIEW
   ↓
   POST /interview/start
   → Creates session
   → Returns first question

2. ANSWER QUESTIONS (Loop)
   ↓
   POST /interview/answer
   → Submit answer
   → AI evaluates answer
   → Returns score & feedback
   ↓
   GET /interview/next-question/{session_id}
   → Get next question
   → Repeat until all questions answered

3. COMPLETE INTERVIEW
   ↓
   POST /interview/complete/{session_id}
   → Calculate final scores
   → Generate AI recommendation
   → Return summary

4. GENERATE REPORT
   ↓
   GET /interview/report/{session_id}?generate_pdf=true
   → Generate PDF report
   → Return detailed report with PDF path
```

---

## 🔌 API Endpoints

### 1. Get Available Roles

```http
GET /interview/available-roles
Authorization: Bearer {jwt_token}
```

**Response:**
```json
{
  "roles": ["backend_engineer", "frontend_engineer", ...],
  "count": 5,
  "role_display_names": {
    "backend_engineer": "Backend Engineer",
    ...
  }
}
```

---

### 2. Start Interview

```http
POST /interview/start
Authorization: Bearer {jwt_token}
Content-Type: application/json

{
  "candidate_id": "user123",
  "role": "backend_engineer"
}
```

**Response:**
```json
{
  "session_id": "uuid-here",
  "role": "backend_engineer",
  "total_questions": 15,
  "message": "Welcome to your Backend Engineer interview. Let's begin!",
  "first_question": {
    "session_id": "uuid-here",
    "question_id": 1,
    "question_number": 1,
    "total_questions": 15,
    "question_type": "TECHNICAL",
    "question": "Explain the difference between REST and GraphQL APIs...",
    "is_last_question": false
  }
}
```

---

### 3. Submit Answer

```http
POST /interview/answer
Authorization: Bearer {jwt_token}
Content-Type: application/json

{
  "session_id": "uuid-here",
  "candidate_id": "user123",
  "answer": "REST uses multiple endpoints while GraphQL uses a single endpoint..."
}
```

**Response:**
```json
{
  "session_id": "uuid-here",
  "question_id": 1,
  "score": 85.0,
  "communication_score": 78.0,
  "strengths": [
    "Clear explanation of core differences",
    "Mentioned specific use cases",
    "Good structure"
  ],
  "improvements": [
    "Could elaborate on caching differences",
    "Missing discussion of error handling"
  ],
  "next_question_available": true
}
```

---

### 4. Get Next Question

```http
GET /interview/next-question/{session_id}
Authorization: Bearer {jwt_token}
```

**Response:**
```json
{
  "session_id": "uuid-here",
  "question_id": 2,
  "question_number": 2,
  "total_questions": 15,
  "question_type": "TECHNICAL",
  "question": "How would you design a scalable microservices architecture...",
  "is_last_question": false
}
```

---

### 5. Complete Interview

```http
POST /interview/complete/{session_id}
Authorization: Bearer {jwt_token}
```

**Response:**
```json
{
  "session_id": "uuid-here",
  "candidate_id": "user123",
  "role": "backend_engineer",
  "overall_score": 82.5,
  "technical_score": 85.0,
  "behavioral_score": 78.0,
  "communication_score": 80.0,
  "recommendation": "Hire",
  "confidence_percentage": 85.0,
  "summary_text": "The candidate demonstrated strong technical knowledge...",
  "total_questions": 15,
  "started_at": "2026-02-06T10:30:00Z",
  "ended_at": "2026-02-06T11:15:00Z"
}
```

---

### 6. Get Interview Report (with PDF)

```http
GET /interview/report/{session_id}?generate_pdf=true
Authorization: Bearer {jwt_token}
```

**Response:**
```json
{
  "session_id": "uuid-here",
  "summary": { /* same as complete response */ },
  "report_pdf_path": "reports/interview_report_uuid_20260206_111500.pdf",
  "questions_and_answers": [
    {
      "question_id": 1,
      "question_type": "TECHNICAL",
      "question": "Explain the difference...",
      "answer": "REST uses multiple endpoints...",
      "score": 85.0,
      "communication_score": 78.0,
      "strengths": [...],
      "improvements": [...]
    },
    // ... all 15 questions
  ]
}
```

---

## 🤖 AI Evaluation System

### Per-Question Evaluation

**Gemini AI evaluates each answer based on:**
- Coverage of expected key points
- Technical accuracy
- Communication clarity
- Structure and articulation

**Returns:**
- `score` (0-100): Technical correctness
- `communication_score` (0-100): Clarity and structure
- `strengths`: 2-3 specific positive points
- `improvements`: 2-3 areas to improve

### Final Interview Evaluation

**Gemini AI generates:**
- `overall_score`: Weighted average (Technical 50%, Behavioral 30%, Communication 20%)
- `recommendation`: "Strong Hire" | "Hire" | "No Hire" | "Strong No Hire"
- `confidence_percentage`: AI's confidence in recommendation
- `summary_text`: 3-4 sentence executive summary

---

## 📄 PDF Report Features

**Professional PDF includes:**
- Header with candidate info and interview metadata
- Executive summary with recommendation
- Score breakdown table
- Detailed question-by-question analysis
- Strengths and improvements for each answer
- Professional formatting with colors and tables

**Generated in:** `reports/` directory

---

## 🔐 Security

- All endpoints require **JWT authentication**
- Candidates can only access their own interviews
- Session validation on every request
- User ID verification from JWT token

---

## 🚀 Installation & Setup

### 1. Install Dependencies

```bash
cd hr-chat-backend
pip install -r requirements.txt
```

### 2. Environment Variables

Ensure `.env` contains:
```env
GEMINI_API_KEY=your_gemini_api_key_here
MONGODB_URL=your_mongodb_connection_string
JWT_SECRET_KEY=your_secret_key
```

### 3. Run the Server

```bash
python -m app.main
# or
uvicorn app.main:app --reload
```

### 4. Access API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## 📊 Scoring System

### Score Calculation

- **Technical Score**: Average of 10 technical questions
- **Behavioral Score**: Average of 5 behavioral questions
- **Communication Score**: Average across all 15 questions
- **Overall Score**: (Technical × 0.5) + (Behavioral × 0.3) + (Communication × 0.2)

### Recommendation Logic

| Overall Score | Recommendation |
|--------------|----------------|
| 90-100       | Strong Hire    |
| 80-89        | Hire           |
| 60-79        | No Hire        |
| 0-59         | Strong No Hire |

---

## 🎯 Integration with Voice Frontend (Unity)

### Recommended Flow for Voice Interface

1. **Unity sends audio** → Speech-to-Text service → Text answer
2. **Unity calls** `POST /interview/answer` with text
3. **Backend returns** evaluation + next question
4. **Unity converts** question to speech → Plays to candidate
5. **Repeat** until all questions answered
6. **Unity calls** `POST /interview/complete`
7. **Unity displays** scores and can download PDF report

### Voice-Specific Considerations

- Add debouncing for speech recognition
- Implement retry logic for network issues
- Cache questions locally for offline resilience
- Show visual feedback during AI evaluation (takes 2-5 seconds)

---

## 🧪 Testing the System

### Example Test Flow (using curl or Postman)

```bash
# 1. Get JWT token
curl -X POST http://localhost:8000/auth/token \
  -H "Content-Type: application/json" \
  -d '{"user_id": "test_user"}'

# 2. Start interview
curl -X POST http://localhost:8000/interview/start \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"candidate_id": "test_user", "role": "backend_engineer"}'

# 3. Submit answer
curl -X POST http://localhost:8000/interview/answer \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "SESSION_ID_FROM_STEP_2",
    "candidate_id": "test_user",
    "answer": "Your answer here..."
  }'

# 4. Get next question
curl -X GET http://localhost:8000/interview/next-question/SESSION_ID \
  -H "Authorization: Bearer YOUR_TOKEN"

# ... repeat steps 3-4 for all 15 questions ...

# 5. Complete interview
curl -X POST http://localhost:8000/interview/complete/SESSION_ID \
  -H "Authorization: Bearer YOUR_TOKEN"

# 6. Get report with PDF
curl -X GET "http://localhost:8000/interview/report/SESSION_ID?generate_pdf=true" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

## 🔧 Customization

### Adding New Roles

Edit `app/data/question_bank.py`:

```python
QUESTION_BANK["new_role"] = [
    {
        "question_id": 1,
        "type": QuestionType.TECHNICAL,
        "question": "Your question here",
        "expected_points": ["point 1", "point 2", ...]
    },
    # ... 10 technical + 5 behavioral
]
```

### Modifying Scoring Weights

Edit `app/services/ai_service.py` → `generate_final_evaluation()`:

```python
# Change weights in the prompt
# Current: Technical 50%, Behavioral 30%, Communication 20%
```

### Customizing PDF Layout

Edit `app/utils/pdf_generator.py` → Modify styles, colors, and layout

---

## 📝 Notes

- **Existing chat functionality** remains unchanged
- **All interview data** stored separately from chat sessions
- **Gemini API** used for both chat and interview evaluation
- **PDF reports** saved in `reports/` directory (create if doesn't exist)
- **Session IDs** are UUIDs for uniqueness

---

## 🐛 Troubleshooting

### Common Issues

1. **"Role not found" error**
   - Check role name matches exactly (e.g., `backend_engineer` not `Backend Engineer`)

2. **"Session not found" error**
   - Ensure session_id is correct
   - Check session hasn't expired or been completed

3. **PDF generation fails**
   - Ensure `reports/` directory exists and is writable
   - Check reportlab is installed: `pip install reportlab==4.0.7`

4. **AI evaluation timeout**
   - Gemini API can take 2-5 seconds
   - Check internet connection
   - Verify GEMINI_API_KEY is valid

---

## 📚 Next Steps

1. **Test the API** using Swagger UI at `/docs`
2. **Integrate with Unity** voice frontend
3. **Monitor MongoDB** collections for data
4. **Review generated PDFs** in `reports/` directory
5. **Customize questions** for your specific needs

---

## 🎉 Summary

You now have a **complete AI-powered interview system** that:
✅ Conducts structured interviews for 5 roles
✅ Evaluates answers using Gemini AI
✅ Provides real-time feedback
✅ Generates comprehensive PDF reports
✅ Integrates seamlessly with existing backend
✅ Ready for voice interface integration

**All existing chat functionality remains intact!**
