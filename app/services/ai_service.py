"""
AI Service abstraction layer.
This module provides a clean interface for interacting with AI providers.
Currently integrates with Google Gemini, with an intelligent heuristic
evaluation fallback for offline development, rate limits, or API outages.
"""
from typing import List, Dict, Any, Optional
import aiohttp
import asyncio
import json
import ssl
import re
from app.core.config import settings


class AIService:
    """
    Abstraction layer for AI interactions.
    Integrates with Google Gemini, with robust intelligent heuristic fallback.
    """
    
    def __init__(self):
        """Initialize the AI client."""
        self.api_key = settings.GEMINI_API_KEY
        self.model = "gemini-2.0-flash"
        self.api_url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"
    
    async def generate_response(
        self,
        system_prompt: str,
        messages: List[Dict[str, str]],
        max_tokens: int = 500
    ) -> str:
        """
        Generate a response from the AI model or intelligent HR conversational fallback.
        
        Args:
            system_prompt: System prompt defining AI behavior
            messages: List of conversation messages
            max_tokens: Maximum tokens in response
            
        Returns:
            AI-generated response text
        """
        last_user_message = ""
        for m in reversed(messages):
            if m.get("role") == "user":
                last_user_message = m.get("content", "")
                break

        # Attempt Gemini API if key is present
        if self.api_key and self.api_key.strip():
            try:
                conversation_text = system_prompt + "\n\n"
                for msg in messages:
                    role = "User" if msg["role"] == "user" else "Assistant"
                    conversation_text += f"{role}: {msg['content']}\n"
                conversation_text += "Assistant:"
                
                payload = {
                    "contents": [{
                        "parts": [{
                            "text": conversation_text
                        }]
                    }],
                    "generationConfig": {
                        "temperature": 0.7,
                        "maxOutputTokens": max_tokens
                    }
                }
                
                ssl_context = ssl.create_default_context()
                ssl_context.check_hostname = False
                ssl_context.verify_mode = ssl.CERT_NONE
                
                timeout = aiohttp.ClientTimeout(total=15)
                connector = aiohttp.TCPConnector(ssl=ssl_context)
                async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
                    async with session.post(
                        f"{self.api_url}?key={self.api_key}",
                        json=payload
                    ) as response:
                        if response.status == 200:
                            data = await response.json()
                            if "candidates" in data and len(data["candidates"]) > 0:
                                return data["candidates"][0]["content"]["parts"][0]["text"].strip()
            except Exception as e:
                print(f"[AI Service] Gemini generate_response notice: {e}. Using conversational fallback.")
        
        # Intelligent conversational HR fallback
        return self._generate_conversational_fallback(last_user_message)
    
    def _generate_conversational_fallback(self, user_message: str) -> str:
        """Provide a contextual, professional HR assistant response."""
        msg_lower = user_message.lower()
        
        if any(w in msg_lower for w in ["salary", "pay", "compensation", "benefit", "package", "perk"]):
            return (
                "Our compensation packages are competitive and designed to attract top engineering talent. "
                "They include base salary, performance-driven annual bonuses, comprehensive health and wellness benefits, "
                "and equity options. We tailor specific offers based on candidate experience and interview performance."
            )
        elif any(w in msg_lower for w in ["role", "responsibility", "job", "position", "do in this", "duties"]):
            return (
                "This role focuses on building scalable, reliable production systems. You will collaborate with cross-functional "
                "teams, architect clean APIs, implement best testing practices, and optimize system performance. "
                "What specific aspects of our engineering stack or daily workflows would you like to explore?"
            )
        elif any(w in msg_lower for w in ["culture", "team", "environment", "work-life", "values"]):
            return (
                "We cultivate an inclusive, collaborative culture rooted in engineering excellence, mentorship, and high autonomy. "
                "Our team values open design discussions, continuous learning through tech talks, and a healthy work-life balance."
            )
        elif any(w in msg_lower for w in ["interview", "process", "round", "stage", "next step", "timeline"]):
            return (
                "Our interview process consists of this initial conversational screening, followed by a voice-enabled technical and "
                "behavioral assessment, and a final architecture discussion with the engineering lead. We aim to complete the process within two weeks."
            )
        elif any(w in msg_lower for w in ["qualification", "requirement", "require", "skill", "eligible"]):
            return (
                "Key requirements include strong foundational knowledge in data structures and system design, hands-on experience "
                "building robust backend or fullstack services, clear communication skills, and a commitment to code quality."
            )
        elif any(w in msg_lower for w in ["status", "application", "update", "hear back"]):
            return (
                "Your application is currently active. Once this interview session is concluded, your responses and automated evaluation "
                "will be reviewed by our recruitment team, and we will follow up with feedback shortly."
            )
        elif any(w in msg_lower for w in ["hi", "hello", "hey", "good morning", "good afternoon"]):
            return (
                "Hello! Welcome to your HR interview session. I am your HR assistant, here to discuss your background, "
                "share details about the role, and answer any questions you have. How can I help you today?"
            )
        else:
            return (
                f"Thank you for sharing that. In this interview, we want to understand your experience and ensure this role aligns "
                f"with your career goals. Could you tell me more about your recent engineering projects and what you're looking for in your next role?"
            )

    def _heuristic_evaluate_answer(
        self,
        question: str,
        expected_points: List[str],
        candidate_answer: str,
        question_type: str
    ) -> Dict[str, Any]:
        """
        Heuristic evaluation comparing answer against expected points.
        Evaluates technical accuracy, coverage, and communication quality.
        """
        stopwords = {
            'with', 'that', 'this', 'from', 'have', 'were', 'which', 'when',
            'what', 'where', 'your', 'about', 'into', 'over', 'more', 'some',
            'such', 'than', 'them', 'then', 'there', 'they', 'will', 'would'
        }
        words = re.findall(r'\b[a-zA-Z]{3,}\b', candidate_answer.lower())
        word_set = set(words)
        
        covered: List[str] = []
        uncovered: List[str] = []
        
        for pt in expected_points:
            pt_words = [w.lower() for w in re.findall(r'\b[a-zA-Z]{4,}\b', pt) if w.lower() not in stopwords]
            if not pt_words:
                covered.append(pt)
                continue
            matches = sum(1 for w in pt_words if w in word_set or any(w in ans_w or ans_w in w for ans_w in word_set))
            ratio = matches / len(pt_words)
            if ratio >= 0.30 or (len(pt_words) <= 3 and matches >= 1):
                covered.append(pt)
            else:
                uncovered.append(pt)
                
        coverage = len(covered) / max(len(expected_points), 1)
        word_count = len(words)
        
        # Calculate technical score
        if word_count < 8:
            score = min(40.0, 15.0 + word_count * 3.0)
            comm_score = min(45.0, 20.0 + word_count * 3.0)
        else:
            score = 48.0 + (coverage * 44.0) + min(word_count * 0.1, 6.0)
            score = min(96.0, max(35.0, score))
            sentences = [s for s in re.split(r'[.!?]+', candidate_answer) if s.strip()]
            comm_score = 56.0 + min(len(sentences) * 5.0, 20.0) + min(word_count * 0.12, 18.0)
            comm_score = min(95.0, max(40.0, comm_score))
            
        strengths: List[str] = []
        for c in covered[:2]:
            strengths.append(f"Demonstrated understanding of: {c.lower()}")
        if not strengths:
            strengths.append("Provided a direct attempt at answering the prompt")
        if word_count >= 25:
            strengths.append("Structured explanation with clear supporting details")
        else:
            strengths.append("Concise and focused presentation")
            
        improvements: List[str] = []
        for u in uncovered[:2]:
            improvements.append(f"Could elaborate further on: {u.lower()}")
        if not improvements:
            improvements.append("Could include specific production metrics or case studies")
        if word_count < 25:
            improvements.append("Expand on practical trade-offs and implementation considerations")
            
        return {
            "score": round(score, 1),
            "communication_score": round(comm_score, 1),
            "strengths": strengths[:3],
            "improvements": improvements[:3]
        }

    async def evaluate_answer(
        self,
        question: str,
        expected_points: List[str],
        candidate_answer: str,
        question_type: str
    ) -> Dict[str, Any]:
        """
        Evaluate a candidate's answer against expected points.
        
        Args:
            question: The interview question
            expected_points: List of expected answer points
            candidate_answer: Candidate's answer
            question_type: Type of question (TECHNICAL/BEHAVIORAL)
            
        Returns:
            Dictionary with score, communication_score, strengths, improvements
        """
        if self.api_key and self.api_key.strip():
            try:
                prompt = f"""You are an expert technical interviewer evaluating a candidate's answer.

Question Type: {question_type}
Question: {question}

Expected Key Points:
{chr(10).join(f"- {point}" for point in expected_points)}

Candidate's Answer:
{candidate_answer}

Evaluate the answer and provide:
1. A score from 0-100 based on how well the answer covers the expected points
2. A communication score from 0-100 based on clarity, structure, and articulation
3. 2-3 specific strengths in the answer
4. 2-3 specific areas for improvement

Respond ONLY in this exact JSON format (no markdown, no code blocks):
{{
  "score": <number 0-100>,
  "communication_score": <number 0-100>,
  "strengths": ["strength 1", "strength 2", "strength 3"],
  "improvements": ["improvement 1", "improvement 2", "improvement 3"]
}}"""
                
                ssl_context = ssl.create_default_context()
                ssl_context.check_hostname = False
                ssl_context.verify_mode = ssl.CERT_NONE
                
                payload = {
                    "contents": [{
                        "parts": [{
                            "text": prompt
                        }]
                    }],
                    "generationConfig": {
                        "temperature": 0.3,
                        "maxOutputTokens": 1000
                    }
                }
                
                timeout = aiohttp.ClientTimeout(total=20)
                connector = aiohttp.TCPConnector(ssl=ssl_context)
                async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
                    async with session.post(
                        f"{self.api_url}?key={self.api_key}",
                        json=payload
                    ) as response:
                        if response.status == 200:
                            data = await response.json()
                            if "candidates" in data and len(data["candidates"]) > 0:
                                response_text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
                                if "```json" in response_text:
                                    response_text = response_text.split("```json")[1].split("```")[0].strip()
                                elif "```" in response_text:
                                    response_text = response_text.split("```")[1].split("```")[0].strip()
                                evaluation = json.loads(response_text)
                                return {
                                    "score": float(evaluation.get("score", 70)),
                                    "communication_score": float(evaluation.get("communication_score", 70)),
                                    "strengths": evaluation.get("strengths", ["Answer addressed the question"]),
                                    "improvements": evaluation.get("improvements", ["Provide additional technical depth"])
                                }
            except Exception as e:
                print(f"[AI Service] Gemini evaluation notice: {e}. Using heuristic evaluator.")
        
        return self._heuristic_evaluate_answer(question, expected_points, candidate_answer, question_type)

    async def generate_final_evaluation(
        self,
        role: str,
        interview_logs: List[Dict],
        technical_avg: float,
        behavioral_avg: float,
        communication_avg: float
    ) -> Dict[str, Any]:
        """
        Generate final interview evaluation and recommendation.
        
        Args:
            role: Role interviewed for
            interview_logs: List of all question/answer logs
            technical_avg: Average technical score
            behavioral_avg: Average behavioral score
            communication_avg: Average communication score
            
        Returns:
            Dictionary with overall_score, recommendation, confidence, summary
        """
        overall = round((technical_avg * 0.5) + (behavioral_avg * 0.3) + (communication_avg * 0.2), 1)
        role_title = role.replace('_', ' ').title()
        
        if overall >= 85:
            rec = "Strong Hire"
            conf = 90.0
            summary = (
                f"Candidate demonstrated exceptional competency across all evaluated areas for the {role_title} role. "
                f"Technical responses showed deep architectural understanding and clear grasp of core trade-offs. "
                f"Communication was articulate, concise, and professional throughout."
            )
        elif overall >= 72:
            rec = "Hire"
            conf = 85.0
            summary = (
                f"Candidate exhibited solid technical capabilities and behavioral maturity appropriate for the {role_title} position. "
                f"Technical solutions were well-grounded, and communication was clear. "
                f"Recommended for hire with positive indications for team integration and growth."
            )
        elif overall >= 55:
            rec = "No Hire"
            conf = 78.0
            summary = (
                f"Candidate demonstrated basic familiarity with {role_title} fundamentals, but answers lacked the expected depth "
                f"and specificity required for production-level challenges. "
                f"Recommend further practical experience before advancing to subsequent stages."
            )
        else:
            rec = "Strong No Hire"
            conf = 88.0
            summary = (
                f"Candidate struggled to articulate key concepts for the {role_title} role. Significant gaps in technical knowledge "
                f"and communication clarity were observed across multiple questions."
            )
            
        # Try Gemini API if key is configured
        if self.api_key and self.api_key.strip():
            try:
                logs_summary = [
                    f"Q ({l.get('question_type', 'TECH')}): {l.get('question', '')}\nA: {l.get('candidate_answer', '')}\nScore: {l.get('ai_score', 0)}/100"
                    for l in interview_logs
                ]
                prompt = f"""You are a senior hiring manager evaluating a candidate for the {role_title} position.

Interview Performance:
- Technical Score: {technical_avg:.1f}/100
- Behavioral Score: {behavioral_avg:.1f}/100
- Communication Score: {communication_avg:.1f}/100

Detailed Q&A Log:
{chr(10).join(logs_summary[:8])}

Provide JSON:
{{
  "overall_score": <number 0-100>,
  "recommendation": "<Strong Hire|Hire|No Hire|Strong No Hire>",
  "confidence_percentage": <number 0-100>,
  "summary": "<3-4 sentence summary>"
}}"""
                ssl_context = ssl.create_default_context()
                ssl_context.check_hostname = False
                ssl_context.verify_mode = ssl.CERT_NONE
                
                payload = {
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"temperature": 0.3, "maxOutputTokens": 1000}
                }
                timeout = aiohttp.ClientTimeout(total=20)
                connector = aiohttp.TCPConnector(ssl=ssl_context)
                async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
                    async with session.post(f"{self.api_url}?key={self.api_key}", json=payload) as response:
                        if response.status == 200:
                            data = await response.json()
                            if "candidates" in data and len(data["candidates"]) > 0:
                                text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
                                if "```json" in text:
                                    text = text.split("```json")[1].split("```")[0].strip()
                                elif "```" in text:
                                    text = text.split("```")[1].split("```")[0].strip()
                                eval_data = json.loads(text)
                                return {
                                    "overall_score": float(eval_data.get("overall_score", overall)),
                                    "recommendation": eval_data.get("recommendation", rec),
                                    "confidence_percentage": float(eval_data.get("confidence_percentage", conf)),
                                    "summary": eval_data.get("summary", summary)
                                }
            except Exception as e:
                print(f"[AI Service] Gemini final evaluation notice: {e}. Using heuristic final evaluation.")

        return {
            "overall_score": overall,
            "recommendation": rec,
            "confidence_percentage": conf,
            "summary": summary
        }

    async def evaluate_all_answers_batch(
        self,
        role: str,
        qa_pairs: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Evaluate all answers in batch. Attempts Gemini API first,
        with automatic fallback to heuristic evaluation engine.
        
        Args:
            role: Role being interviewed for
            qa_pairs: List of question-answer pairs with expected points
            
        Returns:
            Dictionary with individual evaluations and overall scores
        """
        role_clean = role.replace('_', ' ').title()
        print(f"[AI Service] Starting batch evaluation for {len(qa_pairs)} questions ({role_clean})...")
        
        # 1. Try Gemini API if API key is present
        if self.api_key and self.api_key.strip():
            try:
                qa_list = []
                for idx, qa in enumerate(qa_pairs, 1):
                    qa_list.append(
                        f"Q{idx} ({qa.get('question_type', 'TECHNICAL')}): {qa.get('question', '')}\n"
                        f"Expected: {', '.join(qa.get('expected_points', []))}\n"
                        f"Answer: {qa.get('answer', '')}"
                    )
                
                prompt = f"""Evaluate {role_clean} candidate interview.

{chr(10).join(qa_list)}

Return JSON only (no markdown):
{{
  "evaluations": [{{"question_id": <id>, "score": <0-100>, "communication_score": <0-100>, "strengths": ["..."], "improvements": ["..."]}}],
  "technical_score": <avg tech>,
  "behavioral_score": <avg behavioral>,
  "communication_score": <avg comm>,
  "overall_score": <weighted: tech 50%, behavioral 30%, comm 20%>,
  "recommendation": "<Strong Hire|Hire|No Hire|Strong No Hire>",
  "confidence_percentage": <0-100>,
  "summary": "<2-3 sentences>"
}}"""

                ssl_context = ssl.create_default_context()
                ssl_context.check_hostname = False
                ssl_context.verify_mode = ssl.CERT_NONE
                
                payload = {
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {
                        "temperature": 0.2,
                        "maxOutputTokens": 8000,
                        "topP": 0.8
                    }
                }
                
                timeout = aiohttp.ClientTimeout(total=30)
                connector = aiohttp.TCPConnector(ssl=ssl_context)
                async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
                    async with session.post(f"{self.api_url}?key={self.api_key}", json=payload) as response:
                        if response.status == 200:
                            data = await response.json()
                            if "candidates" in data and len(data["candidates"]) > 0:
                                text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
                                if "```json" in text:
                                    text = text.split("```json")[1].split("```")[0].strip()
                                elif "```" in text:
                                    text = text.split("```")[1].split("```")[0].strip()
                                parsed = json.loads(text)
                                if "evaluations" in parsed and len(parsed["evaluations"]) == len(qa_pairs):
                                    print("[AI Service] Gemini batch evaluation succeeded!")
                                    return {
                                        "evaluations": parsed["evaluations"],
                                        "technical_score": float(parsed.get("technical_score", 75)),
                                        "behavioral_score": float(parsed.get("behavioral_score", 75)),
                                        "communication_score": float(parsed.get("communication_score", 75)),
                                        "overall_score": float(parsed.get("overall_score", 75)),
                                        "recommendation": parsed.get("recommendation", "Hire"),
                                        "confidence_percentage": float(parsed.get("confidence_percentage", 85)),
                                        "summary": parsed.get("summary", "Candidate completed interview.")
                                    }
            except Exception as e:
                print(f"[AI Service] Gemini API evaluation failed: {e}. Transitioning to heuristic evaluator.")

        # 2. Heuristic Batch Evaluation Engine
        print("[AI Service] Executing comprehensive heuristic evaluation engine...")
        evaluations = []
        tech_scores = []
        behav_scores = []
        comm_scores = []
        
        for qa in qa_pairs:
            q_id = qa.get("question_id", 1)
            q_type = qa.get("question_type", "TECHNICAL")
            question = qa.get("question", "")
            expected_points = qa.get("expected_points", [])
            answer = qa.get("answer", "")
            
            res = self._heuristic_evaluate_answer(question, expected_points, answer, q_type)
            evaluations.append({
                "question_id": q_id,
                "score": res["score"],
                "communication_score": res["communication_score"],
                "strengths": res["strengths"],
                "improvements": res["improvements"]
            })
            
            if q_type == "BEHAVIORAL":
                behav_scores.append(res["score"])
            else:
                tech_scores.append(res["score"])
            comm_scores.append(res["communication_score"])
            
        tech_avg = round(sum(tech_scores) / max(len(tech_scores), 1), 1)
        behav_avg = round(sum(behav_scores) / max(len(behav_scores), 1), 1)
        comm_avg = round(sum(comm_scores) / max(len(comm_scores), 1), 1)
        overall = round((tech_avg * 0.5) + (behav_avg * 0.3) + (comm_avg * 0.2), 1)
        
        if overall >= 85:
            rec = "Strong Hire"
            conf = 90.0
            summary = (
                f"Candidate achieved an outstanding score of {overall:.1f}/100 for the {role_clean} position. "
                f"Showed strong command of technical topics ({tech_avg:.1f}/100) and articulate communication ({comm_avg:.1f}/100)."
            )
        elif overall >= 72:
            rec = "Hire"
            conf = 85.0
            summary = (
                f"Candidate performed solidly with an overall score of {overall:.1f}/100 for the {role_clean} position. "
                f"Key concepts were well articulated ({tech_avg:.1f}/100 technical, {behav_avg:.1f}/100 behavioral), indicating strong potential."
            )
        elif overall >= 55:
            rec = "No Hire"
            conf = 80.0
            summary = (
                f"Candidate scored {overall:.1f}/100 for the {role_clean} role. Foundational familiarity is present, "
                f"but answers lacked the required depth in core technical and behavioral aspects."
            )
        else:
            rec = "Strong No Hire"
            conf = 85.0
            summary = (
                f"Candidate scored {overall:.1f}/100 for the {role_clean} position. Notable gaps across technical knowledge "
                f"and structured communication were observed."
            )
            
        print(f"[AI Service] Heuristic evaluation complete! Overall Score: {overall}, Recommendation: {rec}")
        
        return {
            "evaluations": evaluations,
            "technical_score": tech_avg,
            "behavioral_score": behav_avg,
            "communication_score": comm_avg,
            "overall_score": overall,
            "recommendation": rec,
            "confidence_percentage": conf,
            "summary": summary
        }


# Singleton instance
ai_service = AIService()
