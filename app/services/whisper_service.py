"""
Whisper Audio Transcription Service.
Provides audio-to-text transcription using Faster-Whisper model.
"""
from faster_whisper import WhisperModel
from typing import Optional
import os
import tempfile
from pathlib import Path


class WhisperService:
    """
    Audio transcription service using Faster-Whisper.
    Supports multiple models and languages.
    """
    
    def __init__(self, model_size: str = "base"):
        """
        Initialize Whisper model.
        
        Args:
            model_size: Model size - tiny, base, small, medium, large-v2, large-v3
                       'base' is recommended for balance of speed and accuracy
        """
        self.model_size = model_size
        self.model = None
        self.device = "cpu"  # Use "cuda" if GPU available
        self.compute_type = "int8"  # int8 for CPU, float16 for GPU
        
        # Initialize model
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize Whisper model (lazy loading)."""
        try:
            print(f"[Whisper Service] Loading {self.model_size} model...")
            self.model = WhisperModel(
                self.model_size,
                device=self.device,
                compute_type=self.compute_type
            )
            print(f"[Whisper Service] Model loaded successfully")
        except Exception as e:
            print(f"[Whisper Service] Error loading model: {e}")
            raise Exception(f"Failed to load Whisper model: {str(e)}")
    
    async def transcribe_audio(
        self,
        audio_data: bytes,
        language: str = "en"
    ) -> dict:
        """
        Transcribe audio to text.
        
        Args:
            audio_data: Audio file bytes (webm, mp3, wav, etc.)
            language: Language code (en, es, fr, etc.)
            
        Returns:
            Dictionary with transcription and metadata
            {
                "text": "transcribed text",
                "language": "en",
                "duration": 5.2,
                "segments": [...]
            }
        """
        try:
            # Save audio to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as temp_audio:
                temp_audio.write(audio_data)
                temp_audio_path = temp_audio.name
            
            try:
                # Transcribe
                print(f"[Whisper Service] Transcribing audio ({len(audio_data)} bytes)...")
                segments, info = self.model.transcribe(
                    temp_audio_path,
                    language=language,
                    beam_size=5,
                    vad_filter=True,  # Voice Activity Detection
                    vad_parameters=dict(min_silence_duration_ms=500)
                )
                
                # Collect all segments
                transcription_segments = []
                full_text = ""
                
                for segment in segments:
                    transcription_segments.append({
                        "start": segment.start,
                        "end": segment.end,
                        "text": segment.text,
                        "confidence": segment.avg_logprob
                    })
                    full_text += segment.text + " "
                
                full_text = full_text.strip()
                
                print(f"[Whisper Service] Transcription complete: '{full_text[:100]}...'")
                
                return {
                    "text": full_text,
                    "language": info.language,
                    "language_probability": info.language_probability,
                    "duration": info.duration,
                    "segments": transcription_segments,
                    "success": True
                }
                
            finally:
                # Clean up temp file
                if os.path.exists(temp_audio_path):
                    os.unlink(temp_audio_path)
        
        except Exception as e:
            print(f"[Whisper Service] Transcription error: {e}")
            return {
                "text": "",
                "error": str(e),
                "success": False
            }
    
    def get_available_models(self) -> list:
        """Get list of available Whisper models."""
        return [
            "tiny",      # Fastest, least accurate (~1GB RAM)
            "base",      # Good balance (~1GB RAM) - RECOMMENDED
            "small",     # Better accuracy (~2GB RAM)
            "medium",    # High accuracy (~5GB RAM)
            "large-v2",  # Highest accuracy (~10GB RAM)
            "large-v3"   # Latest, highest accuracy (~10GB RAM)
        ]


# Singleton instance
whisper_service = WhisperService(model_size="base")
