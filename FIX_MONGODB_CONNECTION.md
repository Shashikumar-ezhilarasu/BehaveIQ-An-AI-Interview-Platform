# MongoDB Atlas Connection Fix Guide

## Current Status
✅ Backend server is running on http://localhost:8000
⚠️  MongoDB connection is failing with SSL handshake error

## The Problem
The MongoDB Atlas cluster cannot be reached due to one of these issues:
1. **IP Whitelist**: Your current IP address is not allowed
2. **Cluster Status**: The MongoDB cluster might be paused or deleted
3. **Network/Firewall**: Local firewall or network blocking the connection

## Step-by-Step Fix

### Step 1: Check MongoDB Atlas Cluster Status
1. Go to https://cloud.mongodb.com/
2. Log in with your MongoDB Atlas account
3. Select your project
4. Check if the cluster "Cluster0" is **running** (not paused)
5. If paused, click "Resume" to start it

### Step 2: Whitelist Your IP Address
1. In MongoDB Atlas dashboard, click "Network Access" in the left sidebar
2. Click "Add IP Address"
3. Choose one of:
   - **Add Current IP Address** (recommended for development)
   - **Allow Access from Anywhere** (0.0.0.0/0) - for testing only
4. Click "Confirm"
5. Wait 1-2 minutes for the change to propagate

### Step 3: Verify Connection String
1. In MongoDB Atlas, click "Database" in the left sidebar
2. Click "Connect" on your cluster
3. Choose "Connect your application"
4. Copy the connection string
5. Compare with your `.env` file - it should look like:
```
MONGODB_URI=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/dbname?retryWrites=true&w=majority
```

### Step 4: Test the Connection
After making changes in MongoDB Atlas, wait 1-2 minutes, then:

```bash
# Restart the backend server
pkill -9 -f uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Watch the startup logs. You should see:
```
✓ Successfully connected to MongoDB Atlas
```

Instead of:
```
⚠️  Warning: Could not connect to MongoDB
```

## Quick Test Commands

### Get your current IP address:
```bash
curl ifconfig.me
```

### Test DNS resolution:
```bash
nslookup cluster0.2fg5nmo.mongodb.net
```

### Test MongoDB connection:
```bash
python3 test_mongodb.py
```

## Common Issues

### Issue 1: "Could not resolve host"
- **Cause**: DNS cannot find the MongoDB cluster
- **Fix**: Check if the cluster exists in MongoDB Atlas dashboard

### Issue 2: "SSL handshake failed"
- **Cause**: IP address not whitelisted OR cluster is paused
- **Fix**: Add your IP to whitelist AND ensure cluster is running

### Issue 3: "Authentication failed"
- **Cause**: Wrong username or password
- **Fix**: Reset password in MongoDB Atlas > Database Access

## Current MongoDB URI
From your `.env` file:
```
mongodb+srv://<username>:<password>@<cluster>.mongodb.net/hr_chat_db
```

**Username**: `<your-db-username>`
**Password**: `<your-db-password>` (URL encode special characters like `@` as `%40`)
**Cluster**: `<cluster>.mongodb.net`
**Database**: hr_chat_db

## What to Do Now

1. **Go to MongoDB Atlas**: https://cloud.mongodb.com/
2. **Check these 3 things**:
   - ✓ Cluster is running (not paused)
   - ✓ Your IP is whitelisted
   - ✓ User credentials are correct

3. **After fixing, restart the server**:
   ```bash
   # The server will auto-reload when you save changes
   # Or manually restart:
   pkill -9 -f uvicorn
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

4. **Look for this message**:
   ```
   ✓ Successfully connected to MongoDB Atlas
   ```

## Alternative: Use Local MongoDB
If you can't access MongoDB Atlas, install MongoDB locally:

```bash
# Install MongoDB
brew tap mongodb/brew
brew install mongodb-community

# Start MongoDB
brew services start mongodb-community

# Update .env
MONGODB_URI=mongodb://localhost:27017/hr_chat_db
```

Then restart the server.
