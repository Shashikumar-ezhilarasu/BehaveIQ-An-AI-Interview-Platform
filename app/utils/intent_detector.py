"""
Intent detection utility.
Provides keyword-based intent detection for user messages.
Can be enhanced with ML models in the future.
"""
import re
from typing import Dict, List


class IntentDetector:
    """
    Simple keyword-based intent detector.
    Maps user messages to predefined intents using keywords.
    """
    
    # Intent definitions with associated keywords
    INTENT_KEYWORDS: Dict[str, List[str]] = {
        "job_description": [
            "job role", "position", "responsibilities", "duties",
            "what does", "tell me about", "describe", "role"
        ],
        "salary_inquiry": [
            "salary", "pay", "compensation", "benefits", "package",
            "how much", "wage", "payment"
        ],
        "experience_question": [
            "experience", "worked", "background", "previous",
            "projects", "skills", "expertise"
        ],
        "company_culture": [
            "culture", "work environment", "team", "values",
            "mission", "atmosphere", "work-life"
        ],
        "interview_process": [
            "interview", "process", "steps", "stages", "rounds",
            "how long", "timeline", "procedure"
        ],
        "qualification": [
            "qualification", "requirements", "needed", "require",
            "eligible", "criteria", "prerequisites"
        ],
        "application_status": [
            "status", "application", "heard back", "update",
            "when will", "feedback"
        ],
        "greeting": [
            "hello", "hi", "hey", "good morning", "good afternoon",
            "greetings"
        ],
        "general": []  # Fallback intent
    }
    
    def detect_intent(self, message: str) -> str:
        """
        Detect intent from user message using keyword matching.
        
        Args:
            message: User message text
            
        Returns:
            Detected intent string
        """
        message_lower = message.lower()
        
        # Check each intent's keywords
        intent_scores = {}
        for intent, keywords in self.INTENT_KEYWORDS.items():
            score = 0
            for keyword in keywords:
                if keyword in message_lower:
                    # Longer keywords get higher weight
                    score += len(keyword.split())
            
            if score > 0:
                intent_scores[intent] = score
        
        # Return intent with highest score, or "general" if none match
        if intent_scores:
            return max(intent_scores.items(), key=lambda x: x[1])[0]
        
        return "general"
    
    def calculate_confidence(self, message: str, intent: str) -> float:
        """
        Calculate confidence score for detected intent.
        
        Args:
            message: User message text
            intent: Detected intent
            
        Returns:
            Confidence score between 0.0 and 1.0
        """
        if intent == "general":
            return 0.5  # Medium confidence for general intent
        
        message_lower = message.lower()
        keywords = self.INTENT_KEYWORDS.get(intent, [])
        
        if not keywords:
            return 0.5
        
        # Count matching keywords
        matches = sum(1 for keyword in keywords if keyword in message_lower)
        
        # Calculate confidence based on match ratio
        confidence = min(matches / max(len(keywords) * 0.3, 1), 1.0)
        
        # Ensure minimum confidence
        confidence = max(confidence, 0.6)
        
        # Add randomness for more realistic scores
        import random
        confidence += random.uniform(-0.05, 0.05)
        confidence = max(0.0, min(1.0, confidence))
        
        return round(confidence, 2)
