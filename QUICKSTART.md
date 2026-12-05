# 🚀 Quick Start Guide - AI Interview System

## Installation

### 1. Activate Virtual Environment

```bash
cd hr-chat-backend
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI, Uvicorn (existing)
- Motor (MongoDB async driver)
- Pydantic (validation)
- python-jose (JWT)
- aiohttp (HTTP client for Gemini)
- **reportlab** (NEW - PDF generation)

### 3. Configure Environment

Ensure `.env` file exists with:

```env
# MongoDB
MONGODB_URL=your_mongodb_atlas_connection_string

# Gemini API
GEMINI_API_KEY=your_gemini_api_key_here

# JWT
JWT_SECRET_KEY=your_secret_key_here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# App
APP_NAME=HR Interview System
APP_VERSION=2.0.0
DEBUG=True
```

### 4. Start the Server

```bash
python -m app.main
# or
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Access API Documentation

Open in browser:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🧪 Testing the Interview System

### Using Swagger UI (Recommended for First Test)

1. **Go to** http://localhost:8000/docs

2. **Get Authentication Token**
   - Click on `POST /auth/token`
   - Click "Try it out"
   - Enter: `{"user_id": "test_candidate"}`
   - Click "Execute"
   - Copy the `access_token` from response

3. **Authorize**
   - Click the "Authorize" button (top right)
   - Enter: `Bearer YOUR_ACCESS_TOKEN`
   - Click "Authorize"

4. **Get Available Roles**
   - Click on `GET /interview/available-roles`
   - Click "Try it out" → "Execute"
   - You should see 5 roles

5. **Start Interview**
   - Click on `POST /interview/start`
   - Click "Try it out"
   - Enter:
     ```json
     {
       "candidate_id": "test_candidate",
       "role": "backend_engineer"
     }
     ```
   - Click "Execute"
   - **Copy the `session_id`** from response

6. **Submit First Answer**
   - Click on `POST /interview/answer`
   - Click "Try it out"
   - Enter:
     ```json
     {
       "session_id": "YOUR_SESSION_ID_FROM_STEP_5",
       "candidate_id": "test_candidate",
       "answer": "REST uses multiple endpoints for different resources, while GraphQL uses a single endpoint. GraphQL allows clients to request exactly the data they need, reducing over-fetching. REST is simpler for basic CRUD operations, while GraphQL is better for complex data requirements with nested relationships."
     }
     ```
   - Click "Execute"
   - You'll see AI evaluation with score, strengths, and improvements

7. **Get Next Question**
   - Click on `GET /interview/next-question/{session_id}`
   - Enter your session_id
   - Click "Execute"
   - You'll get question #2

8. **Repeat steps 6-7** for all 15 questions

9. **Complete Interview**
   - Click on `POST /interview/complete/{session_id}`
   - Enter your session_id
   - Click "Execute"
   - You'll get final scores and recommendation

10. **Generate PDF Report**
    - Click on `GET /interview/report/{session_id}`
    - Enter your session_id
    - Set `generate_pdf` to `true`
    - Click "Execute"
    - Check the `report_pdf_path` in response
    - PDF will be in `reports/` directory

---

## 📋 Interview Flow Diagram

```
┌─────────────────────────────────────────────────────────┐
│                    START INTERVIEW                      │
│  POST /interview/start                                  │
│  → Returns: session_id + first question                │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              ANSWER CURRENT QUESTION                    │
│  POST /interview/answer                                 │
│  → AI evaluates answer                                  │
│  → Returns: score, feedback, next_question_available   │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
              ┌──────────────┐
              │ More Qs?     │
              └──────┬───────┘
                     │
         ┌───────────┴───────────┐
         │ YES                   │ NO
         ▼                       ▼
┌─────────────────┐    ┌─────────────────────────┐
│ GET NEXT Q      │    │  COMPLETE INTERVIEW     │
│ /next-question  │    │  POST /complete         │
│                 │    │  → Final scores         │
└────────┬────────┘    │  → AI recommendation    │
         │             └────────┬────────────────┘
         │                      │
         └──────────────────────┤
                                ▼
                    ┌────────────────────────┐
                    │  GENERATE PDF REPORT   │
                    │  GET /report           │
                    │  → Detailed PDF        │
                    └────────────────────────┘
```

---

## 🎯 Example: Complete Interview via cURL

```bash
# 1. Get token
TOKEN=$(curl -s -X POST http://localhost:8000/auth/token \
  -H "Content-Type: application/json" \
  -d '{"user_id": "candidate123"}' | jq -r '.access_token')

echo "Token: $TOKEN"

# 2. Start interview
SESSION=$(curl -s -X POST http://localhost:8000/interview/start \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"candidate_id": "candidate123", "role": "backend_engineer"}' | jq -r '.session_id')

echo "Session ID: $SESSION"

# 3. Answer question 1
curl -X POST http://localhost:8000/interview/answer \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{
    \"session_id\": \"$SESSION\",
    \"candidate_id\": \"candidate123\",
    \"answer\": \"REST uses multiple endpoints while GraphQL uses a single endpoint. GraphQL allows precise data fetching.\"
  }" | jq

# 4. Get next question
curl -X GET http://localhost:8000/interview/next-question/$SESSION \
  -H "Authorization: Bearer $TOKEN" | jq

# ... repeat for all 15 questions ...

# 5. Complete interview
curl -X POST http://localhost:8000/interview/complete/$SESSION \
  -H "Authorization: Bearer $TOKEN" | jq

# 6. Get report with PDF
curl -X GET "http://localhost:8000/interview/report/$SESSION?generate_pdf=true" \
  -H "Authorization: Bearer $TOKEN" | jq
```

---

## 🔍 Monitoring & Debugging

### Check MongoDB Collections

```javascript
// In MongoDB Compass or Atlas
use your_database_name

// View interview sessions
db.interview_sessions.find().pretty()

// View interview logs (Q&A)
db.interview_logs.find().pretty()

// View interview summaries
db.interview_summary.find().pretty()
```

### Check Server Logs

The server will print:
- AI evaluation progress
- PDF generation status
- Any errors

### Check Generated PDFs

```bash
ls -lh reports/
# You should see files like:
# interview_report_uuid_20260206_111500.pdf
```

---

## 🎨 Customization Examples

### Add a New Role

Edit `app/data/question_bank.py`:

```python
QUESTION_BANK["devops_engineer"] = [
    {
        "question_id": 1,
        "type": QuestionType.TECHNICAL,
        "question": "Explain CI/CD pipeline and its benefits",
        "expected_points": [
            "Continuous Integration automates testing",
            "Continuous Deployment automates releases",
            "Faster feedback loops",
            "Reduced manual errors",
            "Improved code quality"
        ]
    },
    # ... add 9 more technical + 5 behavioral
]
```

### Modify Scoring Weights

Edit `app/services/ai_service.py` → `generate_final_evaluation()`:

```python
# Change the prompt to adjust weights
# Current: Technical 50%, Behavioral 30%, Communication 20%
# Example: Technical 60%, Behavioral 25%, Communication 15%
```

### Change PDF Styling

Edit `app/utils/pdf_generator.py`:

```python
# Modify colors
self.styles.add(ParagraphStyle(
    name='CustomTitle',
    fontSize=28,  # Larger title
    textColor=colors.HexColor('#0066cc'),  # Blue instead of black
    ...
))
```

---

## ⚠️ Important Notes

1. **Gemini API Rate Limits**
   - Each answer evaluation takes 2-5 seconds
   - Final evaluation takes 3-7 seconds
   - Plan for ~2-3 minutes per complete interview

2. **MongoDB Indexes** (Optional but Recommended)
   ```javascript
   db.interview_sessions.createIndex({ "session_id": 1 })
   db.interview_logs.createIndex({ "session_id": 1 })
   db.interview_summary.createIndex({ "session_id": 1 })
   ```

3. **PDF Storage**
   - PDFs are stored locally in `reports/` directory
   - Consider cloud storage (S3) for production
   - Current naming: `interview_report_{session_id}_{timestamp}.pdf`

4. **Session Management**
   - Sessions don't expire automatically
   - Implement cleanup job for old sessions if needed
   - Current status: ONGOING → COMPLETED

---

## 🐛 Common Issues & Solutions

### Issue: "No module named 'reportlab'"
**Solution:**
```bash
pip install reportlab==4.0.7
```

### Issue: "Gemini API error: 401"
**Solution:**
- Check GEMINI_API_KEY in `.env`
- Verify API key is valid at https://makersuite.google.com/app/apikey

### Issue: "Session not found"
**Solution:**
- Ensure MongoDB is connected
- Check session_id is correct
- Verify session wasn't already completed

### Issue: PDF generation fails
**Solution:**
```bash
# Create reports directory
mkdir -p reports
chmod 755 reports
```

---

## 📊 Performance Expectations

- **Start Interview**: < 100ms
- **Submit Answer (with AI eval)**: 2-5 seconds
- **Get Next Question**: < 50ms
- **Complete Interview (with AI)**: 3-7 seconds
- **Generate PDF**: 1-2 seconds

**Total interview time**: ~15-20 minutes for 15 questions

---

## ✅ Checklist Before Production

- [ ] MongoDB indexes created
- [ ] Gemini API key configured
- [ ] JWT secret is strong and secure
- [ ] CORS origins restricted (not `*`)
- [ ] Error logging configured (Sentry, etc.)
- [ ] PDF storage moved to cloud (S3, GCS)
- [ ] Rate limiting implemented
- [ ] Monitoring and alerts setup
- [ ] Backup strategy for MongoDB
- [ ] Load testing completed

---

## 🎉 You're Ready!

The interview system is fully functional and ready to use. Start the server and test it out!

```bash
uvicorn app.main:app --reload
```

Then visit: **http://localhost:8000/docs**
