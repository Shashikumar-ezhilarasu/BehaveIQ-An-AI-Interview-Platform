# BehaveIQ - AI-Powered HR Interview & Conversational Platform

A production-ready FastAPI backend and web interface for conducting structured technical and behavioral HR interviews. BehaveIQ combines role-specific question banks, voice transcription via Faster-Whisper, batch AI evaluation powered by Google Gemini (with a deterministic heuristic fallback), automated PDF report generation, JWT authentication, and MongoDB Atlas persistence (with an automatic in-memory fallback for local or offline development).

---

## Key Features

### AI-Powered Interview System
- **5 Engineering Roles**: Backend Engineer, Frontend Engineer, Fullstack Engineer, Data Scientist, and ML Engineer.
- **75 Structured Questions**: 10 technical and 5 behavioral questions per role with expected evaluation points.
- **Batch & Per-Question Evaluation**: Evaluate all 15 answers in a single batch call (`POST /interview/submit-all`) or submit answers incrementally (`POST /interview/answer`).
- **Multi-Dimensional Scoring**: Technical (50% weight), behavioral (30% weight), and communication (20% weight) scores combining into an overall score and hiring recommendation (`Strong Hire`, `Hire`, `No Hire`, `Strong No Hire`) with confidence percentages.
- **Resilient AI Pipeline**: Uses Google Gemini API when available and automatically falls back to a local heuristic scoring engine during offline development or API outages.
- **PDF Report Generation**: Generates formatted interview reports using ReportLab with direct browser download support.

### Voice & Conversational Interfaces
- **Voice Interview UI**: Browser-based interview interface (`frontend/voice-interview.html`) supporting speech synthesis and audio recording.
- **Audio Transcription**: Server-side speech-to-text transcription powered by `faster-whisper` (`POST /interview/transcribe`).
- **Conversational HR Assistant**: Context-aware HR chat endpoint (`POST /chat`) with keyword-based intent detection, confidence scoring, and session history retrieval.
- **Unified Landing Page**: Served directly by FastAPI at `/frontend/home.html` (or `/home`).

### Security & Persistence
- **JWT Authentication**: Bearer token generation (`POST /auth/token`) and route-level validation via `python-jose`.
- **Candidate Authorization**: Enforces session ownership so candidates can only access and submit their own interviews.
- **MongoDB Atlas + In-Memory Fallback**: Async CRUD operations via Motor (`AsyncIOMotorClient`), with a transparent in-memory store if MongoDB Atlas is unreachable.

---

## Documentation

| Document | Description |
|----------|-------------|
| [QUICKSTART.md](QUICKSTART.md) | Setup and testing guide |
| [GETTING_STARTED.md](GETTING_STARTED.md) | Detailed onboarding walkthrough |
| [INTERVIEW_SYSTEM.md](INTERVIEW_SYSTEM.md) | Complete interview system documentation |
| [BATCH_EVALUATION_UPDATE.md](BATCH_EVALUATION_UPDATE.md) | Batch evaluation architecture and workflow |
| [WHISPER_INTEGRATION_GUIDE.md](WHISPER_INTEGRATION_GUIDE.md) | Faster-Whisper audio transcription setup |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System architecture diagrams and data flow |
| [TECHNICAL_SPECS.md](TECHNICAL_SPECS.md) | Technical specifications |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | Detailed file structure reference |

---

## Architecture

Layered FastAPI architecture with clear separation of concerns:

```text
hr-chat-backend/
├── app/
│   ├── main.py                         # FastAPI entry point and static mounts
│   ├── core/                           # Configuration and security
│   │   ├── config.py                   # Pydantic settings management
│   │   └── security.py                 # JWT creation and verification
│   ├── api/                            # API route handlers
│   │   ├── auth.py                     # Authentication endpoints
│   │   ├── chat.py                     # Conversational chat endpoints
│   │   ├── health.py                   # Health check endpoint
│   │   └── interview.py                # Interview, transcription, and report endpoints
│   ├── services/                       # Business logic layer
│   │   ├── ai_service.py               # Gemini AI integration and heuristic fallback
│   │   ├── chat_service.py             # Chat orchestration
│   │   ├── interview_service.py        # Interview lifecycle orchestration
│   │   └── whisper_service.py          # Faster-Whisper audio transcription
│   ├── db/                             # Database layer
│   │   ├── mongodb.py                  # Motor client and in-memory fallback
│   │   ├── repositories.py             # Chat repositories
│   │   └── interview_repositories.py   # Interview repositories
│   ├── models/                         # Pydantic schemas
│   │   ├── schemas.py                  # Auth and chat schemas
│   │   └── interview_schemas.py        # Interview request/response schemas
│   ├── data/                           # Static domain resources
│   │   └── question_bank.py            # 75 role-specific interview questions
│   └── utils/                          # Shared utilities
│       ├── intent_detector.py          # Keyword-based intent classifier
│       └── pdf_generator.py            # ReportLab PDF report generator
├── frontend/                           # Static web interfaces
│   ├── home.html                       # Landing page
│   ├── index.html                      # HR chat interface
│   ├── voice-interview.html            # Voice interview interface
│   └── README.md                       # Frontend usage notes
├── reports/                            # Generated PDF reports (gitignored)
├── requirements.txt                    # Python dependencies
├── .env.example                        # Environment variables template
├── test_interview_system.py            # Component verification tests
├── test_ai_evaluation.py               # AI batch evaluation tests
├── test_mongodb.py                     # MongoDB connectivity diagnostic
├── geminitest.py                       # Gemini API connectivity diagnostic
└── README.md                           # Project overview
```

---

## API Endpoints

### Authentication
- `POST /auth/token` - Generate a JWT access token for a `user_id`

### Chat System
- `POST /chat` - Send a message and receive an intent-tagged HR response
- `GET /chat/session/{session_id}` - Retrieve conversation history for a session

### Interview System
- `GET /interview/available-roles` - List available interview roles
- `POST /interview/start` - Start a new interview session and retrieve all questions
- `POST /interview/submit-all` - Submit all answers at once for batch evaluation
- `POST /interview/answer` - Submit a single answer and receive per-question evaluation
- `GET /interview/next-question/{session_id}` - Retrieve the next unanswered question
- `POST /interview/complete/{session_id}` - Finalize an interview and compute summary scores
- `POST /interview/transcribe` - Transcribe uploaded audio using Faster-Whisper
- `GET /interview/report/{session_id}` - Retrieve interview report JSON and generate PDF
- `GET /interview/report/download/{session_id}` - Download the generated PDF report

### System & Frontend
- `GET /health` - Service health check
- `GET /` - Service metadata and route links
- `GET /home` - Redirects to `/frontend/home.html`

---

## Getting Started

### 1. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Copy the example environment file and update the values as needed:

```bash
cp .env.example .env
```

```env
# MongoDB Atlas connection string
MONGODB_URI=mongodb+srv://<username>:<password>@<cluster>.mongodb.net/hr_chat_db?retryWrites=true&w=majority

# JWT configuration
JWT_SECRET_KEY=your-super-secret-key-change-this-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

# Google Gemini configuration
GEMINI_API_KEY=your-gemini-api-key-here

# Application settings
APP_NAME=HR Chat Backend
APP_VERSION=1.0.0
DEBUG=True
```

If `MONGODB_URI` is unreachable or `GEMINI_API_KEY` is omitted/unavailable, the application automatically activates its in-memory database fallback and heuristic evaluation engine so local development continues without interruption.

### 4. Run the Server

```bash
# Development mode with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Or via Python module execution
python -m app.main
```

### 5. Access the Interfaces & API Docs

- Landing Page: `http://localhost:8000/frontend/home.html`
- Voice Interview: `http://localhost:8000/frontend/voice-interview.html`
- HR Chat Assistant: `http://localhost:8000/frontend/index.html`
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## API Usage Examples

### 1. Obtain an Access Token

```bash
TOKEN=$(curl -s -X POST http://localhost:8000/auth/token \
  -H "Content-Type: application/json" \
  -d '{"user_id": "candidate_123"}' | python3 -c "import sys, json; print(json.load(sys.stdin)['access_token'])")
```

### 2. Send a Chat Message

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "session_id": "550e8400-e29b-41d4-a716-446655440000",
    "user_id": "candidate_123",
    "message": "Tell me about this job role"
  }'
```

### 3. Start an Interview and Submit Batch Answers

```bash
# Start interview
SESSION=$(curl -s -X POST http://localhost:8000/interview/start \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"candidate_id": "candidate_123", "role": "backend_engineer"}' | python3 -c "import sys, json; print(json.load(sys.stdin)['session_id'])")

# Download generated PDF report after completion
curl -o report.pdf "http://localhost:8000/interview/report/download/$SESSION" \
  -H "Authorization: Bearer $TOKEN"
```

---

## Scoring & Hiring Recommendations

### Score Weighting
- **Technical Score**: Average across 10 technical questions (50% weight)
- **Behavioral Score**: Average across 5 behavioral questions (30% weight)
- **Communication Score**: Average across all 15 questions (20% weight)

### Recommendation Thresholds

| Overall Score Range | Recommendation |
|---------------------|----------------|
| 90 - 100 | Strong Hire |
| 80 - 89 | Hire |
| 60 - 79 | No Hire |
| 0 - 59 | Strong No Hire |

### Supported Roles
1. **Backend Engineer (`backend_engineer`)** - REST APIs, databases, microservices, system design
2. **Frontend Engineer (`frontend_engineer`)** - React, performance, accessibility, CSS, browser APIs
3. **Fullstack Engineer (`fullstack_engineer`)** - End-to-end architecture, authentication, real-time systems
4. **Data Scientist (`data_scientist`)** - Statistics, ML algorithms, data processing, A/B testing
5. **ML Engineer (`ml_engineer`)** - Model deployment, MLOps, production ML, monitoring

---

## Testing

Run the component and AI evaluation test suites:

```bash
python3 test_interview_system.py
python3 test_ai_evaluation.py
```

---

## Customization

- **Add Interview Roles**: Add new role entries to `QUESTION_BANK` in `app/data/question_bank.py`.
- **Modify AI Provider**: Update `AIService` in `app/services/ai_service.py`.
- **Customize HR Persona**: Edit `HR_SYSTEM_PROMPT` in `app/services/chat_service.py`.
- **Add Chat Intents**: Extend `INTENT_KEYWORDS` in `app/utils/intent_detector.py`.
- **Customize PDF Reports**: Adjust layout and styling in `app/utils/pdf_generator.py`.

---

## Production Deployment

- Set `DEBUG=False` in `.env`.
- Generate a strong `JWT_SECRET_KEY` (for example, `openssl rand -hex 32`).
- Restrict `allow_origins` in `app/main.py` to trusted frontend domains.
- Configure MongoDB Atlas IP allowlists and database user permissions.
- Run behind a reverse proxy (such as Nginx) with HTTPS enabled:

```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

---

## Troubleshooting

- **MongoDB Connection Issues**: Verify `MONGODB_URI` formatting, Atlas network allowlists, and credentials. When unreachable, the in-memory fallback activates automatically.
- **JWT Token Errors**: Confirm `JWT_SECRET_KEY` is configured and requests include `Authorization: Bearer <token>`.
- **Gemini API Errors**: Check `GEMINI_API_KEY` validity and API quota. When unavailable, the heuristic evaluator handles scoring.
- **PDF Generation Issues**: Confirm `reportlab` is installed and the `reports/` directory is writable.

---

## License

See [LICENSE](LICENSE) for license details.
