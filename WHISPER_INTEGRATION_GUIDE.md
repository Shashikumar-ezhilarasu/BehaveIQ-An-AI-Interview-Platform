# 🎤 Whisper AI Integration Guide

## Voice Transcription System

ConvoHR uses **OpenAI's Whisper AI** (via faster-whisper) for audio transcription, replacing browser-based speech recognition with a backend-controlled solution that is **Unity-compatible** and provides consistent, high-quality transcription.

---

## Why Whisper Instead of Web Speech API?

### ❌ Web Speech API Limitations

- **Browser-only** - Not available in Unity or native apps
- **Not backend-accessible** - Can't be used from Python/FastAPI
- **Chrome/Edge dependency** - Relies on specific browser engines
- **No offline mode** - Requires internet + browser
- **Limited control** - Can't customize or tune

### ✅ Whisper AI Advantages

- **Backend-controlled** - Runs on your FastAPI server
- **Unity-compatible** - Works with any platform (web, mobile, Unity)
- **Consistent quality** - Same transcription across all platforms
- **Offline capable** - Can run without internet (if model is local)
- **Customizable** - Choose model size, language, parameters
- **Production-ready** - Battle-tested by OpenAI

---

## Architecture

### Old Architecture (Web Speech API)

```
Browser → Web Speech API (Chrome Engine) → Text
         ↓ (Browser-dependent, Unity ❌)
```

### New Architecture (Whisper AI)

```
Browser/Unity → Record Audio → Send to FastAPI Backend
                                      ↓
                              Whisper AI transcription
                                      ↓
                              Return Text
         ✅ Works everywhere (Web, Unity, Mobile)
```

---

## Technical Stack

### Backend Components

**Library**: `faster-whisper`

- Optimized Whisper implementation
- 4x faster than original Whisper
- Lower memory usage
- CTranslate2 backend (C++ acceleration)

**Installation**:

```bash
pip install faster-whisper
```

**Dependencies**:

```
faster-whisper==1.2.1
├── ctranslate2>=4.0
├── huggingface-hub>=0.21
├── onnxruntime>=1.14
├── av>=11
└── tokenizers>=0.13
```

### Frontend Components

**API**: MediaRecorder API

- Browser-native audio recording
- Supported formats: webm, mp3, wav
- Real-time audio capture
- No external dependencies

---

## Whisper Models

### Available Models

| Model        | Size | RAM   | Speed   | Accuracy | Use Case             |
| ------------ | ---- | ----- | ------- | -------- | -------------------- |
| **tiny**     | 39M  | ~1GB  | Fastest | Basic    | Quick testing        |
| **base**     | 74M  | ~1GB  | Fast    | Good     | ✅ **RECOMMENDED**   |
| **small**    | 244M | ~2GB  | Medium  | Better   | High accuracy needed |
| **medium**   | 769M | ~5GB  | Slow    | High     | Professional use     |
| **large-v2** | 1.5B | ~10GB | Slowest | Highest  | Maximum accuracy     |
| **large-v3** | 1.5B | ~10GB | Slowest | Latest   | Cutting edge         |

### Current Configuration

```python
# app/services/whisper_service.py
WhisperModel(
    model_size="base",        # Good balance of speed and accuracy
    device="cpu",             # Use "cuda" if GPU available
    compute_type="int8"       # int8 for CPU, float16 for GPU
)
```

---

## API Endpoints

### 1. Transcribe Audio

**Endpoint**: `POST /interview/transcribe`

**Request**:

```http
POST /interview/transcribe HTTP/1.1
Host: localhost:8000
Authorization: Bearer <jwt_token>
Content-Type: multipart/form-data

audio: <audio_file_binary>
```

**Supported Audio Formats**:

- webm (recommended for browsers)
- mp3
- wav
- m4a
- ogg
- flac

**Response**:

```json
{
  "text": "This is the transcribed answer to the interview question",
  "language": "en",
  "duration": 5.2,
  "success": true
}
```

**Error Response**:

```json
{
  "detail": "Transcription failed: <error_message>",
  "success": false
}
```

---

## Frontend Implementation

### HTML5 Audio Recording

```javascript
// Initialize microphone
const mediaStream = await navigator.mediaDevices.getUserMedia({ audio: true });

// Create recorder
const mediaRecorder = new MediaRecorder(mediaStream, {
  mimeType: "audio/webm;codecs=opus",
});

// Collect audio chunks
let audioChunks = [];
mediaRecorder.ondataavailable = (event) => {
  audioChunks.push(event.data);
};

// Start recording
mediaRecorder.start();

// Stop recording
mediaRecorder.stop();

// On stop, send to backend
mediaRecorder.onstop = async () => {
  const audioBlob = new Blob(audioChunks, { type: "audio/webm" });

  // Send to backend
  const formData = new FormData();
  formData.append("audio", audioBlob, "recording.webm");

  const response = await fetch("/interview/transcribe", {
    method: "POST",
    headers: { Authorization: `Bearer ${token}` },
    body: formData,
  });

  const result = await response.json();
  console.log("Transcription:", result.text);
};
```

### Unity Integration (Future)

```csharp
// Unity C# example
using UnityEngine;
using UnityEngine.Networking;
using System.Collections;

public class WhisperIntegration : MonoBehaviour
{
    public IEnumerator TranscribeAudio(byte[] audioData, string token)
    {
        // Create form data
        WWWForm form = new WWWForm();
        form.AddBinaryData("audio", audioData, "recording.webm", "audio/webm");

        // Create request
        UnityWebRequest request = UnityWebRequest.Post(
            "https://your-api.com/interview/transcribe",
            form
        );
        request.SetRequestHeader("Authorization", "Bearer " + token);

        // Send
        yield return request.SendWebRequest();

        if (request.result == UnityWebRequest.Result.Success)
        {
            string json = request.downloadHandler.text;
            TranscriptionResult result = JsonUtility.FromJson<TranscriptionResult>(json);
            Debug.Log("Transcription: " + result.text);
        }
    }
}

[System.Serializable]
public class TranscriptionResult
{
    public string text;
    public string language;
    public float duration;
    public bool success;
}
```

---

## Performance

### Transcription Speed

| Audio Duration | Model | Transcription Time |
| -------------- | ----- | ------------------ |
| 5 seconds      | base  | ~0.5-1 second      |
| 10 seconds     | base  | ~1-2 seconds       |
| 30 seconds     | base  | ~3-5 seconds       |
| 60 seconds     | base  | ~6-10 seconds      |

**Note**: Times are for CPU. GPU is 3-4x faster.

### Resource Usage

**CPU (base model)**:

- RAM: ~1GB
- CPU: 30-50% single core during transcription
- Storage: ~150MB (model file)

**GPU (if available)**:

- VRAM: ~1GB
- GPU Utilization: 20-40%
- 3-4x faster than CPU

---

## Configuration Options

### Model Selection

Change model in `app/services/whisper_service.py`:

```python
# For faster transcription (lower accuracy)
whisper_service = WhisperService(model_size="tiny")

# For better accuracy (slower)
whisper_service = WhisperService(model_size="small")

# For maximum accuracy (much slower)
whisper_service = WhisperService(model_size="large-v3")
```

### Language Support

Whisper supports 99 languages:

```python
# Specify language in transcription
result = await whisper_service.transcribe_audio(
    audio_data,
    language="es"  # Spanish
)

# Available: en, es, fr, de, it, pt, pl, tr, ru, nl, cs, ar, zh, ja, ko, etc.
```

### Advanced Parameters

```python
segments, info = model.transcribe(
    audio_path,
    language="en",
    beam_size=5,                    # Higher = better quality, slower
    vad_filter=True,                # Voice Activity Detection
    vad_parameters=dict(
        min_silence_duration_ms=500 # Ignore short silences
    ),
    condition_on_previous_text=True,# Use context from previous segments
    temperature=0.0                 # Deterministic output
)
```

---

## Troubleshooting

### Common Issues

#### 1. **Microphone Permission Denied**

```javascript
// Error: NotAllowedError
Solution: Ensure HTTPS or localhost, ask user to allow microphone
```

#### 2. **Whisper Model Not Found**

```python
# Error: Model not found
Solution: First run downloads model (takes 1-2 minutes)
# Model cached in: ~/.cache/huggingface/hub/
```

#### 3. **Slow Transcription**

```python
# Solution 1: Use smaller model
whisper_service = WhisperService(model_size="tiny")

# Solution 2: Use GPU
self.device = "cuda"
self.compute_type = "float16"
```

#### 4. **Empty Transcription**

```python
# Possible causes:
# - Audio too quiet
# - Wrong audio format
# - Background noise
# Solution: Check audio levels, use wav format for testing
```

---

## Testing

### 1. Test Backend Directly

```bash
# Record audio using any tool, then:
curl -X POST http://localhost:8000/interview/transcribe \
  -H "Authorization: Bearer <token>" \
  -F "audio=@test_audio.webm"
```

### 2. Test with Python

```python
import requests

with open('test_audio.webm', 'rb') as f:
    files = {'audio': f}
    headers = {'Authorization': 'Bearer YOUR_TOKEN'}
    response = requests.post(
        'http://localhost:8000/interview/transcribe',
        files=files,
        headers=headers
    )
    print(response.json())
```

### 3. Test Frontend

```javascript
// Open browser console and run:
navigator.mediaDevices
  .getUserMedia({ audio: true })
  .then((stream) => console.log("Microphone access granted"))
  .catch((err) => console.error("Microphone denied:", err));
```

---

## Production Deployment

### 1. **Model Caching**

First deployment will download model (~150MB for base):

```bash
# Pre-download model
python -c "from faster_whisper import WhisperModel; WhisperModel('base')"
```

### 2. **GPU Acceleration** (Optional)

For faster transcription:

```bash
# Install CUDA-enabled version
pip install faster-whisper[cuda]

# Update service
self.device = "cuda"
self.compute_type = "float16"
```

### 3. **Load Balancing**

For high traffic:

- Use multiple FastAPI workers
- Each worker loads model separately
- Consider model caching service (Redis)

### 4. **Monitoring**

```python
# Add logging
print(f"[Whisper] Processing {len(audio_data)/1024}KB audio")
print(f"[Whisper] Transcription took {duration}s")
print(f"[Whisper] Result: {text[:100]}...")
```

---

## Comparison

| Feature          | Web Speech API | Whisper AI               |
| ---------------- | -------------- | ------------------------ |
| Platform         | Browser only   | Any (Web, Unity, Mobile) |
| Backend Control  | ❌ No          | ✅ Yes                   |
| Unity Compatible | ❌ No          | ✅ Yes                   |
| Accuracy         | Good           | Excellent                |
| Cost             | Free           | Free (open source)       |
| Offline          | ❌ No          | ✅ Yes (local model)     |
| Customization    | Limited        | Full control             |
| Languages        | Limited        | 99 languages             |
| Setup            | None           | pip install              |
| Latency          | Instant        | 1-5 seconds              |

---

## Next Steps

### Current Status

✅ Whisper integrated  
✅ Backend endpoint ready  
✅ Frontend MediaRecorder working  
✅ HTML demo functional

### Future Enhancements

- [ ] Unity SDK implementation
- [ ] Mobile app integration (React Native / Flutter)
- [ ] Real-time streaming transcription
- [ ] Custom fine-tuned models
- [ ] Multi-language support UI
- [ ] Offline mode for mobile

---

## Resources

- **Faster-Whisper Docs**: https://github.com/guillaumekln/faster-whisper
- **OpenAI Whisper**: https://github.com/openai/whisper
- **MediaRecorder API**: https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder
- **Unity Audio Recording**: https://docs.unity3d.com/ScriptReference/AudioSource.html

---

**🎉 You now have a production-ready, Unity-compatible voice interview system!**
