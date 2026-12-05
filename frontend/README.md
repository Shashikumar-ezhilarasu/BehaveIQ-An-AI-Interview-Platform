# 🎤 Voice-Enabled HR Interview Frontend

## 📁 Files

### 1. **home.html** - Landing Page
Choose between chat interface or voice interview.

### 2. **index.html** - Chat Interface (Original)
Traditional text-based chat with AI HR assistant.

### 3. **voice-interview.html** - Voice Interview System ✨ NEW!
Complete voice-enabled interview with speech-to-text and text-to-speech.

---

## 🚀 Quick Start

### 1. Start the Backend Server
```bash
cd hr-chat-backend
source venv/bin/activate
python -m app.main
```

Server should be running on: http://localhost:8000

### 2. Open the Frontend
Simply open any HTML file in your browser:

**Recommended**: Start with `home.html`
```bash
open frontend/home.html
```

Or directly:
- **Voice Interview**: `open frontend/voice-interview.html`
- **Chat Interface**: `open frontend/index.html`

---

## 🎤 Voice Interview Features

### 🔊 Text-to-Speech (HR Questions)
- Click the **🔊 speaker button** to hear the question
- AI reads questions in natural voice
- Adjustable speech rate and pitch

### 🎙️ Speech-to-Text (Candidate Answers)
- Click the **🎤 microphone button** to start recording
- Speak your answer naturally
- Real-time transcription appears as you speak
- Click again to stop recording

### 📊 Real-Time AI Evaluation
- Instant feedback after each answer
- Technical score (0-100)
- Communication score (0-100)
- Strengths and improvements
- Voice feedback of your score

### 📈 Interview Flow
1. **Setup**: Enter candidate ID and select role
2. **Questions**: 15 questions (10 technical + 5 behavioral)
3. **Voice Interaction**: Listen to questions, speak answers
4. **Feedback**: Get instant AI evaluation
5. **Results**: Final scores and recommendation
6. **Report**: Download PDF report

---

## 🎯 How to Use Voice Interview

### Step 1: Setup
1. Open `voice-interview.html` in Chrome or Edge
2. Enter your Candidate ID (e.g., `candidate_123`)
3. Select a role:
   - Backend Engineer
   - Frontend Engineer
   - Fullstack Engineer
   - Data Scientist
   - ML Engineer
4. Click **"Start Voice Interview"**

### Step 2: Answer Questions
1. **Listen**: Click 🔊 to hear the question
2. **Record**: Click 🎤 to start recording your answer
3. **Speak**: Answer naturally (transcript appears in real-time)
4. **Stop**: Click 🎤 again to stop recording
5. **Review**: Check your transcript
6. **Submit**: Click "Submit Answer"

### Step 3: Get Feedback
- AI evaluates your answer (takes 2-5 seconds)
- See your scores and feedback
- Listen to voice feedback
- Click "Next Question" to continue

### Step 4: Complete Interview
- After 15 questions, get final results
- View overall score and recommendation
- Download PDF report
- Start new interview or exit

---

## 🎨 Features Breakdown

### Voice Controls
| Button | Function | Visual Feedback |
|--------|----------|-----------------|
| 🔊 | Play/Stop question audio | Pulsing animation when speaking |
| 🎤 | Start/Stop recording | Pulsing red when recording |

### Real-Time Feedback
- **Technical Score**: How well you answered the question
- **Communication Score**: Clarity and structure of your answer
- **Strengths**: What you did well
- **Improvements**: Areas to enhance

### Progress Tracking
- Question counter (e.g., "Question 3 of 15")
- Visual progress bar
- Question type badge (TECHNICAL/BEHAVIORAL)

---

## 🔧 Browser Compatibility

### ✅ Fully Supported
- **Chrome** (Desktop & Mobile)
- **Edge** (Desktop)

### ⚠️ Limited Support
- **Safari** (iOS/macOS) - Speech recognition may not work
- **Firefox** - Speech recognition not supported

### 💡 Recommendation
Use **Google Chrome** for the best experience.

---

## 🐛 Troubleshooting

### Issue: "Speech recognition not supported"
**Solution**: Use Chrome or Edge browser

### Issue: Microphone not working
**Solution**: 
1. Check browser permissions
2. Allow microphone access when prompted
3. Check system microphone settings

### Issue: No audio for questions
**Solution**:
1. Check system volume
2. Ensure speakers/headphones are connected
3. Try clicking 🔊 again

### Issue: "Authentication failed"
**Solution**:
1. Ensure backend server is running
2. Check `http://localhost:8000/health`
3. Verify CORS is enabled in backend

### Issue: Transcript not appearing
**Solution**:
1. Speak clearly and at normal pace
2. Check microphone is working
3. Try stopping and restarting recording

---

## 📊 Interview Roles & Questions

Each role has **15 questions** (10 technical + 5 behavioral):

### Backend Engineer
- REST vs GraphQL
- Microservices architecture
- Database indexing
- API rate limiting
- System design

### Frontend Engineer
- React/Vue concepts
- Performance optimization
- Accessibility
- CSS techniques
- Browser APIs

### Fullstack Engineer
- End-to-end development
- Authentication systems
- Real-time features
- API design
- Deployment

### Data Scientist
- Statistical methods
- ML algorithms
- Data preprocessing
- A/B testing
- Model evaluation

### ML Engineer
- Model deployment
- MLOps practices
- Production ML
- Model monitoring
- Scalability

---

## 🎯 Scoring System

### Individual Question Scores
- **Technical Score**: 0-100 (content accuracy)
- **Communication Score**: 0-100 (clarity & structure)

### Final Interview Scores
- **Technical Score**: Average of 10 technical questions (50% weight)
- **Behavioral Score**: Average of 5 behavioral questions (30% weight)
- **Communication Score**: Average across all 15 questions (20% weight)
- **Overall Score**: Weighted average

### Recommendations
| Score | Recommendation |
|-------|----------------|
| 90-100 | Strong Hire ✨ |
| 80-89 | Hire ✅ |
| 60-79 | No Hire ⚠️ |
| 0-59 | Strong No Hire ❌ |

---

## 🎨 Customization

### Change Colors
Edit the CSS gradient in `voice-interview.html`:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Adjust Speech Rate
Modify the `utterance.rate` value:
```javascript
utterance.rate = 0.9; // 0.1 to 2.0 (default: 1.0)
```

### Change Voice
Add voice selection:
```javascript
const voices = synthesis.getVoices();
utterance.voice = voices[0]; // Select different voice
```

---

## 📱 Mobile Support

The voice interview is **mobile-responsive**:
- Adapts to smaller screens
- Touch-friendly buttons
- Optimized layouts

**Note**: Mobile browsers may have limited speech recognition support.

---

## 🔐 Security

- JWT authentication required
- User verification on all API calls
- No sensitive data stored in browser
- Secure HTTPS recommended for production

---

## 📄 PDF Reports

After completing the interview:
1. Click "Download PDF Report"
2. Report is generated on the backend
3. Check `hr-chat-backend/reports/` directory
4. Report includes:
   - Overall scores
   - Question-by-question analysis
   - Strengths and improvements
   - Hiring recommendation

---

## 🎉 Tips for Best Results

### For Candidates
1. **Speak clearly** at a normal pace
2. **Structure your answers** (intro, body, conclusion)
3. **Use technical terms** appropriately
4. **Give examples** when possible
5. **Stay focused** on the question

### For Interviewers
1. Ensure **quiet environment**
2. Test **microphone** before starting
3. Use **headphones** for better audio
4. Have **stable internet** connection
5. Close **unnecessary tabs** for performance

---

## 🚀 Next Steps

1. **Test the system**: Try a complete interview
2. **Review feedback**: Understand the AI evaluation
3. **Check PDF reports**: See the generated reports
4. **Customize questions**: Add your own in `question_bank.py`
5. **Deploy**: Set up for production use

---

## 📞 Support

For issues:
1. Check browser console for errors
2. Verify backend is running (`http://localhost:8000/docs`)
3. Review backend logs
4. Check microphone permissions

---

**Built with ❤️ using Web Speech API, FastAPI, and Gemini AI**

**Version 2.0** - Now with Voice Interview Support! 🎤
