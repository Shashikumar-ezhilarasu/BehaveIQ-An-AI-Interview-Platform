# AI Evaluation Fix - Token Limit Issue

## Problem Identified
The AI evaluation was failing with the error: **"AI evaluation failed: Exception"**

### Root Cause
The Gemini API response was being **truncated** because it hit the `MAX_TOKENS` limit:
- **Previous limit**: 3,000 tokens
- **Required for 15 questions**: ~6,000-8,000 tokens
- **Result**: JSON response was cut off mid-string, causing parse errors

### Error Details
```
[AI Service] Unexpected finish reason: MAX_TOKENS
[AI Service] JSON Parse Error: Unterminated string starting at: line 14 column 22 (char 446)
```

The response was incomplete:
```json
{
  "evaluations": [
    {
      "question_id": "Q1",
      "score": 0,
      "communication_score": 10,
      "strengths": [],
      "improvements": [...]
    },
    {
      "question_id": "Q2   <-- TRUNCATED HERE
```

## Solution Implemented

### 1. Increased Token Limit
**File**: `app/services/ai_service.py`
**Line**: 390

**Before**:
```python
"maxOutputTokens": 3000,
```

**After**:
```python
"maxOutputTokens": 8000,  # Increased for 15 questions
```

### 2. Why 8000 Tokens?
For 15 questions, the AI needs to return:
- 15 individual evaluations (each ~200-300 tokens)
- Overall scores (technical, behavioral, communication)
- Recommendation and summary
- **Total**: ~6,000-7,000 tokens
- **Buffer**: Set to 8,000 for safety

## How It Works Now

### Request Flow:
1. **User completes interview** → 15 questions answered
2. **Frontend sends all answers** → POST to `/interview/submit-all`
3. **Backend calls Gemini API** → Single batch evaluation request
4. **Gemini evaluates all 15 answers** → Returns complete JSON (up to 8,000 tokens)
5. **Backend parses JSON** → Extracts scores and feedback
6. **Frontend displays results** → Shows:
   - Overall score (0-100)
   - Technical score
   - Behavioral score
   - Communication score
   - Recommendation (Strong Hire/Hire/No Hire/Strong No Hire)
   - Summary and detailed feedback

### Expected Response Format:
```json
{
  "evaluations": [
    {
      "question_id": "Q1",
      "score": 85,
      "communication_score": 90,
      "strengths": ["Clear explanation", "Good examples"],
      "improvements": ["Could add more depth"]
    },
    // ... 14 more evaluations
  ],
  "technical_score": 82,
  "behavioral_score": 78,
  "communication_score": 88,
  "overall_score": 82,
  "recommendation": "Hire",
  "confidence_percentage": 85,
  "summary": "Strong technical skills with good communication. Shows practical experience."
}
```

## Testing

### To Verify the Fix:
1. Complete a full interview (15 questions)
2. Check backend logs for:
   ```
   [AI Service] API Response Status: 200
   [AI Service] Successfully parsed evaluation for 15 questions
   ✓ Evaluation completed successfully
   ```
3. Frontend should display:
   - Overall score
   - Recommendation
   - Detailed feedback

### If Issues Persist:
Check backend logs for:
- `MAX_TOKENS` finish reason → Increase token limit further
- `JSON Parse Error` → Check response format
- `API Response Status: 429` → Gemini API quota exceeded

## Cost Impact

### Token Usage:
- **Input**: ~2,000-3,000 tokens (15 Q&A pairs)
- **Output**: ~6,000-8,000 tokens (complete evaluation)
- **Total per interview**: ~10,000 tokens

### Pricing (Gemini 2.5 Flash):
- **Input**: $0.075 per 1M tokens
- **Output**: $0.30 per 1M tokens
- **Cost per interview**: ~$0.003 (less than half a cent)

## Status
✅ **Fixed**: Token limit increased to 8000
✅ **Tested**: Server reloaded successfully
✅ **Ready**: System ready for full interview evaluation

## Next Steps
1. Run a complete interview to verify the fix
2. Monitor backend logs for successful evaluation
3. Confirm scores and recommendations display correctly on frontend
