# 🎯 Interview System Architecture & Flow

## System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                             │
│  (Unity Voice Frontend / Web App / Mobile App)                  │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP/REST API
                         │ JWT Authentication
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                      API LAYER (FastAPI)                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ Auth Router  │  │ Chat Router  │  │Interview     │         │
│  │ /auth/*      │  │ /chat/*      │  │Router        │         │
│  │              │  │              │  │/interview/*  │         │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘         │
│         │                 │                  │                  │
└─────────┼─────────────────┼──────────────────┼──────────────────┘
          │                 │                  │
          ▼                 ▼                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                    SERVICE LAYER                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ Auth Service │  │ Chat Service │  │ Interview    │         │
│  │              │  │              │  │ Service      │         │
│  └──────────────┘  └──────┬───────┘  └──────┬───────┘         │
│                            │                  │                  │
│                            └────────┬─────────┘                  │
│                                     ▼                            │
│                          ┌──────────────────┐                   │
│                          │   AI Service     │                   │
│                          │  (Gemini API)    │                   │
│                          └──────────────────┘                   │
└─────────────────────────────────┬───────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                    REPOSITORY LAYER                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ Session Repo │  │ Message Repo │  │ Interview    │         │
│  │              │  │              │  │ Repos        │         │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘         │
└─────────┼──────────────────┼──────────────────┼─────────────────┘
          │                  │                  │
          └──────────────────┴──────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DATA LAYER (MongoDB)                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │  sessions    │  │  messages    │  │ interview_   │         │
│  │              │  │              │  │ sessions     │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ bot_         │  │ interview_   │  │ interview_   │         │
│  │ responses    │  │ logs         │  │ summary      │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
```

---

## Interview Flow - Detailed Sequence

### Phase 1: Interview Initialization

```
User/Unity                API                 Service              AI/Gemini         MongoDB
    │                     │                     │                     │                │
    │ POST /interview/start                     │                     │                │
    ├────────────────────►│                     │                     │                │
    │                     │ start_interview()   │                     │                │
    │                     ├────────────────────►│                     │                │
    │                     │                     │ validate role       │                │
    │                     │                     │ generate session_id │                │
    │                     │                     │                     │                │
    │                     │                     │ create_session()    │                │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │                     │    INSERT      │
    │                     │                     │◄─────────────────────────────────────┤
    │                     │                     │                     │                │
    │                     │                     │ get_questions()     │                │
    │                     │                     │ (from question_bank)│                │
    │                     │                     │                     │                │
    │                     │◄────────────────────┤                     │                │
    │◄────────────────────┤ {session_id, first_question}              │                │
    │                     │                     │                     │                │
```

### Phase 2: Question-Answer Loop (Repeated 15 times)

```
User/Unity                API                 Service              AI/Gemini         MongoDB
    │                     │                     │                     │                │
    │ POST /interview/answer                    │                     │                │
    ├────────────────────►│                     │                     │                │
    │                     │ submit_answer()     │                     │                │
    │                     ├────────────────────►│                     │                │
    │                     │                     │ get_session()       │                │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │◄─────────────────────────────────────┤
    │                     │                     │                     │                │
    │                     │                     │ get_current_question│                │
    │                     │                     │ (from question_bank)│                │
    │                     │                     │                     │                │
    │                     │                     │ evaluate_answer()   │                │
    │                     │                     ├────────────────────►│                │
    │                     │                     │                     │ Gemini API     │
    │                     │                     │                     │ Evaluation     │
    │                     │                     │                     │ (2-5 sec)      │
    │                     │                     │◄────────────────────┤                │
    │                     │                     │ {score, strengths,  │                │
    │                     │                     │  improvements}      │                │
    │                     │                     │                     │                │
    │                     │                     │ log_question_answer()                │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │                     │    INSERT      │
    │                     │                     │◄─────────────────────────────────────┤
    │                     │                     │                     │                │
    │                     │                     │ update_question_index()              │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │                     │    UPDATE      │
    │                     │                     │◄─────────────────────────────────────┤
    │                     │◄────────────────────┤                     │                │
    │◄────────────────────┤ {score, feedback, next_available}         │                │
    │                     │                     │                     │                │
    │                     │                     │                     │                │
    │ GET /interview/next-question              │                     │                │
    ├────────────────────►│                     │                     │                │
    │                     │ get_next_question() │                     │                │
    │                     ├────────────────────►│                     │                │
    │                     │                     │ get_session()       │                │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │◄─────────────────────────────────────┤
    │                     │                     │                     │                │
    │                     │                     │ get_question()      │                │
    │                     │                     │ (from question_bank)│                │
    │                     │◄────────────────────┤                     │                │
    │◄────────────────────┤ {next_question}     │                     │                │
    │                     │                     │                     │                │
```

### Phase 3: Interview Completion & Evaluation

```
User/Unity                API                 Service              AI/Gemini         MongoDB
    │                     │                     │                     │                │
    │ POST /interview/complete                  │                     │                │
    ├────────────────────►│                     │                     │                │
    │                     │ complete_interview()│                     │                │
    │                     ├────────────────────►│                     │                │
    │                     │                     │ get_session()       │                │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │◄─────────────────────────────────────┤
    │                     │                     │                     │                │
    │                     │                     │ get_all_logs()      │                │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │◄─────────────────────────────────────┤
    │                     │                     │ {15 Q&A logs}       │                │
    │                     │                     │                     │                │
    │                     │                     │ calculate_scores()  │                │
    │                     │                     │ - technical_avg     │                │
    │                     │                     │ - behavioral_avg    │                │
    │                     │                     │ - communication_avg │                │
    │                     │                     │                     │                │
    │                     │                     │ generate_final_evaluation()          │
    │                     │                     ├────────────────────►│                │
    │                     │                     │                     │ Gemini API     │
    │                     │                     │                     │ Final Eval     │
    │                     │                     │                     │ (3-7 sec)      │
    │                     │                     │◄────────────────────┤                │
    │                     │                     │ {overall_score,     │                │
    │                     │                     │  recommendation,    │                │
    │                     │                     │  confidence,        │                │
    │                     │                     │  summary}           │                │
    │                     │                     │                     │                │
    │                     │                     │ complete_session()  │                │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │                     │    UPDATE      │
    │                     │                     │                     │  status=COMPLETED
    │                     │                     │◄─────────────────────────────────────┤
    │                     │                     │                     │                │
    │                     │                     │ create_summary()    │                │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │                     │    INSERT      │
    │                     │                     │◄─────────────────────────────────────┤
    │                     │◄────────────────────┤                     │                │
    │◄────────────────────┤ {InterviewSummary}  │                     │                │
    │                     │                     │                     │                │
```

### Phase 4: PDF Report Generation

```
User/Unity                API                 Service              PDF Gen           MongoDB
    │                     │                     │                     │                │
    │ GET /interview/report?generate_pdf=true   │                     │                │
    ├────────────────────►│                     │                     │                │
    │                     │ get_interview_report()                    │                │
    │                     ├────────────────────►│                     │                │
    │                     │                     │ get_summary()       │                │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │◄─────────────────────────────────────┤
    │                     │                     │                     │                │
    │                     │                     │ get_all_logs()      │                │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │◄─────────────────────────────────────┤
    │                     │◄────────────────────┤                     │                │
    │                     │                     │                     │                │
    │                     │ pdf_generator.generate_report()           │                │
    │                     ├───────────────────────────────────────────►│                │
    │                     │                     │                     │ Create PDF     │
    │                     │                     │                     │ - Header       │
    │                     │                     │                     │ - Summary      │
    │                     │                     │                     │ - Scores       │
    │                     │                     │                     │ - Q&A Details  │
    │                     │◄───────────────────────────────────────────┤                │
    │                     │ {pdf_path}          │                     │                │
    │                     │                     │                     │                │
    │                     │ update_report_path()│                     │                │
    │                     ├────────────────────►│                     │                │
    │                     │                     ├─────────────────────────────────────►│
    │                     │                     │                     │    UPDATE      │
    │                     │                     │◄─────────────────────────────────────┤
    │                     │◄────────────────────┤                     │                │
    │◄────────────────────┤ {summary, Q&A, pdf_path}                  │                │
    │                     │                     │                     │                │
```

---

## Data Flow Through System

### Question Bank → Interview Session

```
┌─────────────────────────────────────────┐
│      QUESTION_BANK (Static Data)       │
│  ┌───────────────────────────────────┐ │
│  │ backend_engineer: [               │ │
│  │   {id: 1, type: TECHNICAL,        │ │
│  │    question: "...",                │ │
│  │    expected_points: [...]},       │ │
│  │   ... 15 questions total           │ │
│  │ ]                                  │ │
│  └───────────────────────────────────┘ │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│     INTERVIEW SESSION (MongoDB)         │
│  {                                      │
│    session_id: "uuid",                  │
│    candidate_id: "user123",             │
│    role: "backend_engineer",            │
│    current_question_index: 0,           │
│    status: "ONGOING"                    │
│  }                                      │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│    INTERVIEW LOGS (MongoDB)             │
│  [                                      │
│    {session_id, question_id: 1,         │
│     question: "...", answer: "...",     │
│     ai_score: 85, strengths: [...],     │
│     improvements: [...]},               │
│    ... 15 logs total                    │
│  ]                                      │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│   INTERVIEW SUMMARY (MongoDB)           │
│  {                                      │
│    session_id: "uuid",                  │
│    overall_score: 82.5,                 │
│    technical_score: 85.0,               │
│    behavioral_score: 78.0,              │
│    recommendation: "Hire",              │
│    summary_text: "...",                 │
│    report_path: "reports/..."           │
│  }                                      │
└─────────────────────────────────────────┘
```

---

## AI Evaluation Pipeline

### Per-Question Evaluation

```
┌──────────────────────────────────────────────────────────┐
│                    INPUT                                 │
│  - Question: "Explain REST vs GraphQL..."               │
│  - Expected Points: ["multiple endpoints", ...]         │
│  - Candidate Answer: "REST uses..."                     │
│  - Question Type: "TECHNICAL"                           │
└────────────────────┬─────────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────────┐
│              GEMINI AI EVALUATION                        │
│  Prompt:                                                 │
│  "You are an expert interviewer. Evaluate this answer    │
│   based on expected points. Provide:                     │
│   1. Score 0-100                                         │
│   2. Communication score 0-100                           │
│   3. 2-3 strengths                                       │
│   4. 2-3 improvements"                                   │
│                                                          │
│  Temperature: 0.3 (consistent evaluation)                │
│  Max Tokens: 1000                                        │
└────────────────────┬─────────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────────┐
│                   OUTPUT (JSON)                          │
│  {                                                       │
│    "score": 85.0,                                        │
│    "communication_score": 78.0,                          │
│    "strengths": [                                        │
│      "Clear explanation of differences",                 │
│      "Mentioned specific use cases"                      │
│    ],                                                    │
│    "improvements": [                                     │
│      "Could elaborate on caching",                       │
│      "Missing error handling discussion"                 │
│    ]                                                     │
│  }                                                       │
└──────────────────────────────────────────────────────────┘
```

### Final Interview Evaluation

```
┌──────────────────────────────────────────────────────────┐
│                    INPUT                                 │
│  - Role: "backend_engineer"                              │
│  - 15 Interview Logs (all Q&A with scores)               │
│  - Technical Avg: 85.0                                   │
│  - Behavioral Avg: 78.0                                  │
│  - Communication Avg: 80.0                               │
└────────────────────┬─────────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────────┐
│          GEMINI AI FINAL EVALUATION                      │
│  Prompt:                                                 │
│  "You are a senior hiring manager. Based on:             │
│   - Technical: 85/100                                    │
│   - Behavioral: 78/100                                   │
│   - Communication: 80/100                                │
│   - Detailed Q&A logs                                    │
│                                                          │
│   Provide:                                               │
│   1. Overall score (weighted: T50%, B30%, C20%)          │
│   2. Recommendation (Strong Hire/Hire/No Hire/...)       │
│   3. Confidence percentage                               │
│   4. Executive summary (3-4 sentences)"                  │
│                                                          │
│  Temperature: 0.3                                        │
│  Max Tokens: 1500                                        │
└────────────────────┬─────────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────────┐
│                   OUTPUT (JSON)                          │
│  {                                                       │
│    "overall_score": 82.5,                                │
│    "recommendation": "Hire",                             │
│    "confidence_percentage": 85.0,                        │
│    "summary": "The candidate demonstrated strong         │
│     technical knowledge in backend systems with solid    │
│     understanding of REST APIs and microservices.        │
│     Communication was clear and structured. Some areas   │
│     for growth in advanced topics."                      │
│  }                                                       │
└──────────────────────────────────────────────────────────┘
```

---

## MongoDB Collections Schema

### interview_sessions
```javascript
{
  _id: ObjectId,
  session_id: "uuid-string",
  candidate_id: "user123",
  role: "backend_engineer",
  current_question_index: 0,  // 0-14
  status: "ONGOING" | "COMPLETED" | "ABANDONED",
  started_at: ISODate,
  ended_at: ISODate | null
}
```

### interview_logs
```javascript
{
  _id: ObjectId,
  session_id: "uuid-string",
  role: "backend_engineer",
  question_id: 1,
  question_type: "TECHNICAL" | "BEHAVIORAL",
  question: "Question text...",
  candidate_answer: "Answer text...",
  ai_score: 85.0,
  communication_score: 78.0,
  strengths: ["strength 1", "strength 2"],
  improvements: ["improvement 1", "improvement 2"],
  timestamp: ISODate
}
```

### interview_summary
```javascript
{
  _id: ObjectId,
  session_id: "uuid-string",
  candidate_id: "user123",
  role: "backend_engineer",
  overall_score: 82.5,
  technical_score: 85.0,
  behavioral_score: 78.0,
  communication_score: 80.0,
  recommendation: "Hire" | "Strong Hire" | "No Hire" | "Strong No Hire",
  confidence_percentage: 85.0,
  summary_text: "Executive summary...",
  total_questions: 15,
  started_at: ISODate,
  ended_at: ISODate,
  report_path: "reports/interview_report_uuid_timestamp.pdf",
  created_at: ISODate
}
```

---

## Error Handling Flow

```
┌────────────────────────────────────────────────────────┐
│              API Request Received                      │
└────────────────────┬───────────────────────────────────┘
                     │
                     ▼
              ┌──────────────┐
              │ JWT Valid?   │
              └──────┬───────┘
                     │
         ┌───────────┴───────────┐
         │ NO                    │ YES
         ▼                       ▼
    ┌─────────┐         ┌──────────────┐
    │ 401     │         │ Validate     │
    │ Unauth  │         │ Request Body │
    └─────────┘         └──────┬───────┘
                               │
                    ┌──────────┴──────────┐
                    │ Valid?              │
                    └──────┬──────────────┘
                           │
              ┌────────────┴────────────┐
              │ NO                      │ YES
              ▼                         ▼
         ┌─────────┐            ┌──────────────┐
         │ 400     │            │ Execute      │
         │ Bad Req │            │ Service      │
         └─────────┘            └──────┬───────┘
                                       │
                            ┌──────────┴──────────┐
                            │ Success?            │
                            └──────┬──────────────┘
                                   │
                      ┌────────────┴────────────┐
                      │ ValueError              │ Success
                      ▼                         ▼
                 ┌─────────┐            ┌──────────────┐
                 │ 400     │            │ 200/201      │
                 │ Bad Req │            │ Success      │
                 └─────────┘            └──────────────┘
                      │
                      │ Other Exception
                      ▼
                 ┌─────────┐
                 │ 500     │
                 │ Server  │
                 │ Error   │
                 └─────────┘
```

---

## Performance Optimization Points

1. **Database Queries**
   - Index on `session_id` for all collections
   - Index on `candidate_id` for user queries
   - Limit query results appropriately

2. **AI API Calls**
   - Use lower temperature (0.3) for consistent evaluation
   - Limit max tokens to reduce latency
   - Consider caching for identical answers (future)

3. **PDF Generation**
   - Generate asynchronously
   - Store in cloud storage (S3) for production
   - Implement cleanup job for old PDFs

4. **Session Management**
   - Implement session timeout (e.g., 2 hours)
   - Cleanup abandoned sessions periodically
   - Consider Redis for active session caching

---

This architecture ensures:
✅ Clean separation of concerns
✅ Scalable design
✅ Easy to extend with new roles
✅ Robust error handling
✅ Production-ready structure
