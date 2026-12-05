"""
Test MongoDB connection directly to diagnose the SSL issue
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import ssl
import certifi

import os

# MongoDB URI
MONGODB_URI = os.getenv("MONGODB_URI", "mongodb+srv://<username>:<password>@<cluster>.mongodb.net/hr_chat_db?retryWrites=true&w=majority&tlsAllowInvalidCertificates=true")

async def test_connection():
    print("Testing MongoDB connection...")
    print(f"URI: {MONGODB_URI[:50]}...")
    
    try:
        # Try with tlsCAFile
        print("\n1. Trying with tlsCAFile...")
        client = AsyncIOMotorClient(MONGODB_URI, tlsCAFile=certifi.where())
        await client.admin.command('ping')
        print("✓ SUCCESS with tlsCAFile!")
        client.close()
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
    
    try:
        # Try with default
        print("\n2. Trying with default settings...")
        client = AsyncIOMotorClient(MONGODB_URI)
        await client.admin.command('ping')
        print("✓ SUCCESS with default!")
        client.close()
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
    
    try:
        # Try without srv
        print("\n3. Trying direct connection (non-SRV)...")
        direct_uri = "mongodb://<username>:<password>@<shard-00-00>.mongodb.net:27017,<shard-00-01>.mongodb.net:27017,<shard-00-02>.mongodb.net:27017/hr_chat_db?ssl=true&replicaSet=atlas-shard-0&authSource=admin"
        client = AsyncIOMotorClient(direct_uri)
        await client.admin.command('ping')
        print("✓ SUCCESS with direct connection!")
        client.close()
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
    
    print("\n❌ All connection methods failed!")
    print("\nPossible issues:")
    print("1. MongoDB Atlas firewall - IP address not whitelisted")
    print("2. Invalid credentials")
    print("3. Python 3.12 + macOS SSL/TLS compatibility issue")
    print("4. MongoDB cluster is down or unreachable")
    return False

if __name__ == "__main__":
    asyncio.run(test_connection())
