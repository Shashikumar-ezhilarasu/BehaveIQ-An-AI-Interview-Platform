# MongoDB Connection Issue - SSL Handshake Error

## Problem
The application cannot connect to MongoDB Atlas due to SSL/TLS handshake errors:
```
SSL handshake failed: [SSL: TLSV1_ALERT_INTERNAL_ERROR] tlsv1 alert internal error
```

## Root Cause
This is a known compatibility issue between:
- Python 3.12.4
- macOS OpenSSL implementation  
- MongoDB Atlas SSL/TLS requirements

## Solutions (In Order of Preference)

### Solution 1: Downgrade Python (Recommended if it was working before)
If this was working previously, you likely had Python 3.10 or 3.11:

```bash
# Install Python 3.11 using Homebrew
brew install python@3.11

# Create virtual environment with Python 3.11
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Solution 2: Update MongoDB Atlas Network Settings
1. Go to MongoDB Atlas Dashboard
2. Navigate to Network Access
3. Add your current IP address to the whitelist
4. Or add `0.0.0.0/0` to allow all IPs (for testing only)

### Solution 3: Use MongoDB Connection String with Different SSL Settings
Update `.env` file:
```bash
# Try without SRV
MONGODB_URI=mongodb://<username>:<password>@<cluster>.mongodb.net:27017/hr_chat_db?ssl=true&authSource=admin

# Or try with different SSL parameters
MONGODB_URI=mongodb+srv://<username>:<password>@<cluster>.mongodb.net/hr_chat_db?retryWrites=true&w=majority&ssl=true&ssl_cert_reqs=CERT_NONE
```

### Solution 4: Downgrade PyMongo
Try an older version of pymongo that works better with Python 3.12:

```bash
pip install pymongo==4.3.3 motor==3.1.1
```

### Solution 5: Use Local MongoDB (For Development)
Install MongoDB locally:

```bash
# Install MongoDB Community Edition
brew tap mongodb/brew
brew install mongodb-community

# Start MongoDB
brew services start mongodb-community

# Update .env
MONGODB_URI=mongodb://localhost:27017/hr_chat_db
```

## Quick Test
Run the diagnostic script:
```bash
python3 test_mongodb.py
```

This will test different connection methods and help identify the exact issue.

## Temporary Workaround
If you need to test the AI evaluation features without MongoDB, you can:
1. Mock the database calls
2. Use in-memory storage
3. Skip database persistence temporarily

The AI evaluation system (Gemini API) works independently of MongoDB, so the core functionality can still be tested.

## Current Status
- ✅ Backend server: Can start
- ✅ Gemini API: Working perfectly
- ✅ AI Evaluation: Tested and working
- ❌ MongoDB Connection: SSL handshake failing
- ❌ Interview Start: Blocked by MongoDB requirement

## Recommendation
Since you mentioned it was working before, the most likely solution is that you were using a different Python version. Check your previous Python version and downgrade to that version.
