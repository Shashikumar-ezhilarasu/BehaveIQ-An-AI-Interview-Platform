# HR Interview System - AI-Powered Conversational Platform

A production-ready FastAPI backend system for conducting AI-powered HR interviews with candidates. Features **structured technical and behavioral interviews**, real-time AI evaluation, comprehensive PDF reports, JWT authentication, MongoDB Atlas storage, and Gemini AI integration with a clean, maintainable architecture.

## 🌟 Key Features

### 🎯 AI-Powered Interview System (NEW!)
- **5 Engineering Roles**: Backend, Frontend, Fullstack, Data Science, ML Engineering
- **75 Predefined Questions**: 10 technical + 5 behavioral per role
- **Real-time AI Evaluation**: Gemini AI evaluates each answer with scores and feedback
- **Comprehensive Scoring**: Technical, behavioral, and communication scores
- **Professional PDF Reports**: Detailed interview reports with recommendations
- **Hiring Recommendations**: AI-generated hiring decisions with confidence scores

### 💬 Conversational Chat System
- Real-time AI interactions with HR persona
- Session management and conversation history
- Intent detection with confidence scoring

### 🔐 Enterprise Security
- JWT-based authentication
- Secure token generation and validation
- Protected endpoints with Bearer token scheme

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| **[QUICKSTART.md](QUICKSTART.md)** | 🚀 Setup and testing guide - **START HERE** |
| **[INTERVIEW_SYSTEM.md](INTERVIEW_SYSTEM.md)** | 📖 Complete interview system documentation |
| **[ARCHITECTURE.md](ARCHITECTURE.md)** | 🏗️ Architecture diagrams and data flow |
| **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** | ✅ Implementation overview |
| **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** | 📁 Complete file structure |

---

## 🏗️ Architecture

Clean layered architecture with separation of concerns:

```
hr-chat-backend/
├── app/
│   ├── main.py                      # FastAPI application entry point
│   ├── core/                        # Core configuration and security
│   │   ├── config.py               # Settings management
│   │   └── security.py             # JWT authentication utilities
│   ├── api/                         # API route handlers
│   │   ├── auth.py                 # Authentication endpoints
│   │   ├── chat.py                 # Chat endpoints
│   │   ├── health.py               # Health check endpoint
│   │   └── interview.py            # ✨ Interview endpoints (NEW)
│   ├── services/                    # Business logic layer
│   │   ├── ai_service.py           # AI provider abstraction (EXTENDED)
│   │   ├── chat_service.py         # Chat orchestration
│   │   └── interview_service.py    # ✨ Interview orchestration (NEW)
│   ├── db/                          # Database layer
│   │   ├── mongodb.py              # MongoDB connection
│   │   ├── repositories.py         # Chat data access layer
│   │   └── interview_repositories.py # ✨ Interview data access (NEW)
│   ├── models/                      # Pydantic schemas
│   │   ├── schemas.py              # Chat request/response models
│   │   └── interview_schemas.py    # ✨ Interview models (NEW)
│   ├── data/                        # ✨ Static resources (NEW)
│   │   └── question_bank.py        # ✨ 75 interview questions (NEW)
│   └── utils/                       # Helper utilities
│       ├── intent_detector.py      # Intent detection logic
│       └── pdf_generator.py        # ✨ PDF report generation (NEW)
├── reports/                         # ✨ Generated PDF reports (NEW)
├── frontend/                        # Demo HTML/CSS frontend
│   └── index.html                  # Single-page demo interface
├── requirements.txt                 # Python dependencies
├── .env.example                    # Environment variables template
├── test_interview_system.py        # ✨ Component tests (NEW)
└── README.md                       # This file
```

## 🚀 Core Features

### 🎯 AI-Powered Interview System

- **Structured Interviews**: 15 questions per role (10 technical + 5 behavioral)
- **5 Engineering Roles**: Backend, Frontend, Fullstack, Data Science, ML Engineering
- **Real-time AI Evaluation**: Gemini AI evaluates each answer instantly
- **Comprehensive Scoring**:
  - Technical score (0-100)
  - Behavioral score (0-100)
  - Communication score (0-100)
  - Overall weighted score
- **Detailed Feedback**: Strengths and improvements for each answer
- **Hiring Recommendations**: AI-generated decisions with confidence scores
- **Professional PDF Reports**: Comprehensive interview reports with all details

### Authentication

- JWT-based authentication with configurable expiration
- Secure token generation and validation
- Protected endpoints with Bearer token scheme

### Chat System

- Real-time conversational AI interactions
- Session management with MongoDB persistence
- Context-aware responses using conversation history
- Intent detection with confidence scoring
- Professional HR persona with customizable system prompts

### Database

- MongoDB Atlas cloud integration
- Async operations with Motor driver
- Structured collections:
  - **Chat System**: `sessions`, `messages`, `bot_responses`, `evaluation_logs`
  - **Interview System**: `interview_sessions`, `interview_logs`, `interview_summary`

### API Endpoints

#### Authentication
- `POST /auth/token` - Generate JWT access token

#### Chat System
- `POST /chat` - Send message and receive AI response
- `GET /chat/session/{session_id}` - Retrieve session history

#### Interview System (NEW!)
- `GET /interview/available-roles` - List all available interview roles
- `POST /interview/start` - Start a new interview session
- `POST /interview/answer` - Submit answer and get AI evaluation
- `GET /interview/next-question/{session_id}` - Get next interview question
- `POST /interview/complete/{session_id}` - Complete interview and get final scores
- `GET /interview/report/{session_id}` - Get detailed report with PDF

#### System
- `GET /health` - Health check for monitoring

---

## 🚀 Quick Start

### For Interview System Setup
👉 **See [QUICKSTART.md](QUICKSTART.md)** for detailed setup and testing instructions

### Basic Setup

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```env
# MongoDB Atlas connection string
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/hr_chat?retryWrites=true&w=majority

# JWT secret key (generate a secure random string)
JWT_SECRET_KEY=your-super-secret-key-change-this-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# Gemini API key (for AI evaluation and chat)
GEMINI_API_KEY=your-gemini-api-key-here

# Application settings
APP_NAME=HR Interview System
APP_VERSION=2.0.0
DEBUG=True
```

**Note**: The system now uses **Gemini API** for both chat and interview evaluation. Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey).

### 5. MongoDB Atlas Setup

1. Create a free account at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a new cluster
3. Create a database user with read/write permissions
4. Whitelist your IP address (or use 0.0.0.0/0 for development)
5. Get your connection string and update `MONGODB_URI` in `.env`

### 6. Run the Server

```bash
# Development mode with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Or using Python directly
python -m app.main
```

The server will start at `http://localhost:8000`

### 7. Access Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 📡 API Usage Examples

### 1. Get Authentication Token

```bash
curl -X POST http://localhost:8000/auth/token \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "candidate_123"
  }'
```

Response:

```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer"
}
```

### 2. Send Chat Message

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{
    "session_id": "550e8400-e29b-41d4-a716-446655440000",
    "user_id": "candidate_123",
    "message": "Tell me about this job role"
  }'
```

Response:

```json
{
  "reply": "This role focuses on backend development with Python and FastAPI...",
  "intent": "job_description",
  "confidence": 0.91,
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "timestamp": "2026-02-05T10:30:45.123456"
}
```

### 3. Get Session History

```bash
curl -X GET http://localhost:8000/chat/session/550e8400-e29b-41d4-a716-446655440000 \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

Response:

```json
{
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "messages": [
    {
      "sender": "user",
      "message": "Tell me about this job role",
      "timestamp": "2026-02-05T10:30:00.000000"
    },
    {
      "sender": "bot",
      "message": "This role focuses on backend development...",
      "timestamp": "2026-02-05T10:30:02.000000"
    }
  ]
}
```

### 4. Health Check

```bash
curl http://localhost:8000/health
```

Response:

```json
{
  "status": "ok"
}
```

## 🎨 Frontend Demo

A simple HTML/CSS frontend is included in the `frontend/` directory. Open `frontend/index.html` in your browser to test the API interactively.

**Note:** The frontend uses Google Gemini API as specified. Update the API key in the HTML file before use.

## 🔒 Security Features

- No secrets in code - all credentials via environment variables
- JWT token validation on protected routes
- Proper HTTP status codes (401, 403, 400, 500)
- Graceful error handling for AI/API failures
- CORS configuration for production deployment

## 🧪 Testing

Generate a UUID for session_id:

```python
import uuid
print(str(uuid.uuid4()))
```

## 🛠️ Customization

### Change AI Provider

The AI service is abstracted in `app/services/ai_service.py`. To use a different provider:

1. Modify the `AIService` class
2. Update the `generate_response` method
3. Update environment variables as needed

### Modify HR Persona

Edit the system prompt in `app/services/chat_service.py`:

```python
HR_SYSTEM_PROMPT = """Your custom prompt here..."""
```

### Add More Intents

Update `app/utils/intent_detector.py` with new keywords:

```python
INTENT_KEYWORDS = {
    "your_new_intent": ["keyword1", "keyword2"],
    # ...
}
```

## 📦 Production Deployment

### Environment Variables

- Set `DEBUG=False`
- Use strong `JWT_SECRET_KEY` (generate with `openssl rand -hex 32`)
- Restrict CORS origins in `app/main.py`
- Use specific IP whitelist in MongoDB Atlas

### Recommended Setup

- Use gunicorn with uvicorn workers
- Set up reverse proxy (nginx)
- Enable HTTPS
- Configure logging
- Set up monitoring and health checks

Example production command:

```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## 🐛 Troubleshooting

### MongoDB Connection Issues

- Verify connection string format
- Check IP whitelist in Atlas
- Ensure database user has correct permissions

### JWT Token Errors

- Verify `JWT_SECRET_KEY` is set
- Check token expiration time
- Ensure Bearer token format: `Authorization: Bearer <token>`

### OpenAI API Errors

- Verify API key is valid
- Check API quota and billing
- Handle rate limits with retry logic

## 🎯 Interview System Usage

### Complete Interview Flow Example

```bash
# 1. Get authentication token
TOKEN=$(curl -s -X POST http://localhost:8000/auth/token \
  -H "Content-Type: application/json" \
  -d '{"user_id": "candidate_123"}' | jq -r '.access_token')

# 2. Get available roles
curl -X GET http://localhost:8000/interview/available-roles \
  -H "Authorization: Bearer $TOKEN"

# 3. Start interview
SESSION=$(curl -s -X POST http://localhost:8000/interview/start \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "candidate_id": "candidate_123",
    "role": "backend_engineer"
  }' | jq -r '.session_id')

# 4. Submit first answer
curl -X POST http://localhost:8000/interview/answer \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{
    \"session_id\": \"$SESSION\",
    \"candidate_id\": \"candidate_123\",
    \"answer\": \"REST uses multiple endpoints for different resources, while GraphQL uses a single endpoint with flexible queries...\"
  }"

# 5. Get next question
curl -X GET "http://localhost:8000/interview/next-question/$SESSION" \
  -H "Authorization: Bearer $TOKEN"

# ... repeat steps 4-5 for all 15 questions ...

# 6. Complete interview
curl -X POST "http://localhost:8000/interview/complete/$SESSION" \
  -H "Authorization: Bearer $TOKEN"

# 7. Get report with PDF
curl -X GET "http://localhost:8000/interview/report/$SESSION?generate_pdf=true" \
  -H "Authorization: Bearer $TOKEN"
```

### Interview Response Examples

**Answer Evaluation Response:**
```json
{
  "session_id": "uuid-here",
  "question_id": 1,
  "score": 85.0,
  "communication_score": 78.0,
  "strengths": [
    "Clear explanation of core differences",
    "Mentioned specific use cases",
    "Good structure and flow"
  ],
  "improvements": [
    "Could elaborate on caching strategies",
    "Missing discussion of error handling differences"
  ],
  "next_question_available": true
}
```

**Final Interview Summary:**
```json
{
  "session_id": "uuid-here",
  "candidate_id": "candidate_123",
  "role": "backend_engineer",
  "overall_score": 82.5,
  "technical_score": 85.0,
  "behavioral_score": 78.0,
  "communication_score": 80.0,
  "recommendation": "Hire",
  "confidence_percentage": 85.0,
  "summary_text": "The candidate demonstrated strong technical knowledge...",
  "total_questions": 15,
  "started_at": "2026-02-06T10:00:00Z",
  "ended_at": "2026-02-06T10:45:00Z"
}
```

---

## 📊 Interview System Features

### Scoring System
- **Technical Score**: Average of 10 technical questions (50% weight)
- **Behavioral Score**: Average of 5 behavioral questions (30% weight)
- **Communication Score**: Average across all 15 questions (20% weight)
- **Overall Score**: Weighted combination of all three scores

### Hiring Recommendations
| Score Range | Recommendation |
|-------------|----------------|
| 90-100 | Strong Hire |
| 80-89 | Hire |
| 60-79 | No Hire |
| 0-59 | Strong No Hire |

### Available Roles
1. **Backend Engineer** - REST APIs, databases, microservices, system design
2. **Frontend Engineer** - React, performance, accessibility, CSS, browser APIs
3. **Fullstack Engineer** - End-to-end development, authentication, real-time systems
4. **Data Scientist** - Statistics, ML algorithms, data processing, A/B testing
5. **ML Engineer** - Model deployment, MLOps, production ML, monitoring

---

## 🎨 Frontend Demo

A simple HTML/CSS frontend is included in the `frontend/` directory. Open `frontend/index.html` in your browser to test the API interactively.

**Note:** The frontend uses Google Gemini API as specified. Update the API key in the HTML file before use.

## 🔒 Security Features

- No secrets in code - all credentials via environment variables
- JWT token validation on protected routes
- Proper HTTP status codes (401, 403, 400, 500)
- Graceful error handling for AI/API failures
- CORS configuration for production deployment
- User verification (candidates can only access their own interviews)

## 🧪 Testing

### Test Interview System Components
```bash
python3 test_interview_system.py
```

### Generate UUID for session_id
```python
import uuid
print(str(uuid.uuid4()))
```

### Interactive API Testing
Visit http://localhost:8000/docs for Swagger UI with interactive testing

## 🛠️ Customization

### Add New Interview Role

Edit `app/data/question_bank.py`:
```python
QUESTION_BANK["devops_engineer"] = [
    {
        "question_id": 1,
        "type": QuestionType.TECHNICAL,
        "question": "Explain CI/CD pipeline...",
        "expected_points": ["point 1", "point 2", ...]
    },
    # ... 10 technical + 5 behavioral
]
```

### Change AI Provider

The AI service is abstracted in `app/services/ai_service.py`. To use a different provider:

1. Modify the `AIService` class
2. Update the `generate_response` method
3. Update environment variables as needed

### Modify HR Persona

Edit the system prompt in `app/services/chat_service.py`:

```python
HR_SYSTEM_PROMPT = """Your custom prompt here..."""
```

### Customize PDF Reports

Edit `app/utils/pdf_generator.py` to modify:
- Colors and styling
- Layout and formatting
- Content sections

## 📦 Production Deployment

### Environment Variables

- Set `DEBUG=False`
- Use strong `JWT_SECRET_KEY` (generate with `openssl rand -hex 32`)
- Restrict CORS origins in `app/main.py`
- Use specific IP whitelist in MongoDB Atlas

### Recommended Setup

- Use gunicorn with uvicorn workers
- Set up reverse proxy (nginx)
- Enable HTTPS
- Configure logging
- Set up monitoring and health checks
- Use cloud storage (S3/GCS) for PDF reports

Example production command:

```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## 🐛 Troubleshooting

### MongoDB Connection Issues

- Verify connection string format
- Check IP whitelist in Atlas
- Ensure database user has correct permissions

### JWT Token Errors

- Verify `JWT_SECRET_KEY` is set
- Check token expiration time
- Ensure Bearer token format: `Authorization: Bearer <token>`

### Gemini API Errors

- Verify API key is valid
- Check API quota and billing
- Handle rate limits with retry logic
- Each interview takes ~2-3 minutes due to AI evaluation time

### PDF Generation Issues

- Ensure `reports/` directory exists and is writable
- Check reportlab is installed: `pip install reportlab==4.0.7`
- Verify sufficient disk space

## 📝 License

This project is provided as-is for educational and commercial use.

## 🤝 Contributing

Contributions are welcome! Please ensure:

- Clean code with proper comments
- Follow existing architecture patterns
- Update documentation for new features
- Add tests for new functionality

## 📧 Support

For issues and questions:
- Check the documentation files (QUICKSTART.md, INTERVIEW_SYSTEM.md, etc.)
- Review ARCHITECTURE.md for system understanding
- Run test_interview_system.py for component verification
- Create an issue in the repository

---

## 🎉 What's New in v2.0

- ✨ **AI-Powered Interview System** with 75 predefined questions
- ✨ **Real-time AI Evaluation** using Gemini API
- ✨ **Professional PDF Reports** with comprehensive analysis
- ✨ **5 Engineering Roles** with role-specific questions
- ✨ **Comprehensive Scoring** (Technical, Behavioral, Communication)
- ✨ **Hiring Recommendations** with AI confidence scores
- 🔧 **Extended AI Service** with evaluation capabilities
- 📚 **Comprehensive Documentation** (5 detailed guides)

**All existing chat functionality preserved. Zero breaking changes.**

---

**Built with ❤️ using FastAPI, MongoDB Atlas, and Gemini AI**

**Version 2.0** - Now with AI-Powered Interview System
