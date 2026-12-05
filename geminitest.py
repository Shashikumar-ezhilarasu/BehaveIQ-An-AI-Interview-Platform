"""
Simple Gemini API Test Script
Test your Gemini API key and prompts directly without the full application.
"""
import asyncio
import aiohttp
import ssl
import json

# ============================================================================
# CONFIGURATION - Edit these values
# ============================================================================

import os

# Your Gemini API Key (set GEMINI_API_KEY env var or paste your key here)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your-gemini-api-key-here")

# Model to use
MODEL = "gemini-2.5-flash"  # Options: gemini-2.5-flash, gemini-2.0-flash-lite, gemini-1.5-flash

# Your test prompt (edit this to test different prompts)
TEST_PROMPT = """Explain what React is in 2-3 sentences."""

# ============================================================================
# Test Function
# ============================================================================

async def test_gemini():
    """Test Gemini API with the configured prompt."""
    
    print("=" * 80)
    print("🧪 GEMINI API TEST")
    print("=" * 80)
    print(f"\n📋 Configuration:")
    print(f"   Model: {MODEL}")
    print(f"   API Key: {GEMINI_API_KEY[:20]}...{GEMINI_API_KEY[-10:]}")
    print(f"\n💬 Prompt:")
    print(f"   {TEST_PROMPT}")
    print("\n" + "-" * 80)
    print("🚀 Sending request to Gemini API...")
    print("-" * 80 + "\n")
    
    # Construct API URL
    api_url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    
    # Prepare payload
    payload = {
        "contents": [{
            "parts": [{
                "text": TEST_PROMPT
            }]
        }],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 1000
        }
    }
    
    try:
        # SSL context (disable verification for testing)
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Make API call
        connector = aiohttp.TCPConnector(ssl=ssl_context)
        async with aiohttp.ClientSession(connector=connector) as session:
            async with session.post(
                f"{api_url}?key={GEMINI_API_KEY}",
                json=payload
            ) as response:
                status = response.status
                response_text = await response.text()
                
                print(f"📡 Response Status: {status}")
                print("-" * 80)
                
                if status != 200:
                    print(f"\n❌ ERROR: API returned status {status}")
                    print(f"\n📄 Error Response:")
                    print(response_text)
                    print("\n" + "=" * 80)
                    return False
                
                # Parse response
                data = json.loads(response_text)
                
                # Check for candidates
                if "candidates" not in data or len(data["candidates"]) == 0:
                    print(f"\n❌ ERROR: No candidates in response")
                    print(f"\n📄 Full Response:")
                    print(json.dumps(data, indent=2))
                    print("\n" + "=" * 80)
                    return False
                
                # Extract text
                candidate = data["candidates"][0]
                finish_reason = candidate.get("finishReason", "UNKNOWN")
                
                if "content" in candidate and "parts" in candidate["content"]:
                    ai_response = candidate["content"]["parts"][0]["text"]
                    
                    print(f"\n✅ SUCCESS!")
                    print("=" * 80)
                    print(f"\n🤖 Gemini Response:")
                    print("-" * 80)
                    print(ai_response)
                    print("-" * 80)
                    print(f"\n📊 Metadata:")
                    print(f"   Finish Reason: {finish_reason}")
                    print(f"   Response Length: {len(ai_response)} characters")
                    print("\n" + "=" * 80)
                    print("✅ Gemini API is working correctly!")
                    print("=" * 80)
                    return True
                else:
                    print(f"\n❌ ERROR: Invalid response structure")
                    print(f"\n📄 Candidate Data:")
                    print(json.dumps(candidate, indent=2))
                    print("\n" + "=" * 80)
                    return False
                    
    except Exception as e:
        print(f"\n❌ EXCEPTION OCCURRED!")
        print("=" * 80)
        print(f"Error Type: {type(e).__name__}")
        print(f"Error Message: {str(e)}")
        print("\n" + "=" * 80)
        import traceback
        print("\n📋 Full Traceback:")
        print(traceback.format_exc())
        print("=" * 80)
        return False


# ============================================================================
# Main Execution
# ============================================================================

if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("🔬 GEMINI API TESTING TOOL")
    print("=" * 80)
    print("\n📝 Instructions:")
    print("   1. Edit the GEMINI_API_KEY variable above with your API key")
    print("   2. Edit the TEST_PROMPT variable to test different prompts")
    print("   3. Run this script: python3 geminitest.py")
    print("\n" + "=" * 80 + "\n")
    
    # Run the test
    success = asyncio.run(test_gemini())
    
    # Exit with appropriate code
    exit(0 if success else 1)
