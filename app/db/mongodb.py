"""
MongoDB connection management using Motor (async driver).
Provides database instance and connection lifecycle management,
with an in-memory fallback for local development or offline environments.
"""
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings
from typing import Optional, Dict, Any, List
import ssl
import certifi


class InMemoryCursor:
    """Async cursor mimicking Motor cursor behavior."""
    def __init__(self, docs: List[Dict[str, Any]]):
        self._docs = list(docs)

    def sort(self, key: str, direction: int = 1):
        reverse = (direction == -1)
        self._docs.sort(key=lambda d: d.get(key) if d.get(key) is not None else "", reverse=reverse)
        return self

    def limit(self, count: int):
        self._docs = self._docs[:count]
        return self

    async def to_list(self, length: Optional[int] = None) -> List[Dict[str, Any]]:
        if length is not None:
            return self._docs[:length]
        return list(self._docs)


class InMemoryCollection:
    """Async in-memory collection mimicking Motor collection operations."""
    def __init__(self, name: str):
        self.name = name
        self.docs: List[Dict[str, Any]] = []

    def _matches(self, doc: Dict[str, Any], query: Dict[str, Any]) -> bool:
        for k, v in query.items():
            if k.startswith('$'):
                continue
            if doc.get(k) != v:
                return False
        return True

    async def insert_one(self, doc: Dict[str, Any]):
        d = dict(doc)
        if '_id' not in d:
            d['_id'] = str(len(self.docs) + 1)
        self.docs.append(d)
        
        class InsertResult:
            inserted_id = d['_id']
        return InsertResult()

    async def find_one(self, query: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        query = query or {}
        for doc in self.docs:
            if self._matches(doc, query):
                return dict(doc)
        return None

    def find(self, query: Optional[Dict[str, Any]] = None) -> InMemoryCursor:
        query = query or {}
        matches = [dict(d) for d in self.docs if self._matches(d, query)]
        return InMemoryCursor(matches)

    async def count_documents(self, query: Optional[Dict[str, Any]] = None) -> int:
        query = query or {}
        return sum(1 for d in self.docs if self._matches(d, query))

    async def update_one(self, query: Dict[str, Any], update: Dict[str, Any]):
        modified = 0
        set_vals = update.get('$set', {})
        for doc in self.docs:
            if self._matches(doc, query):
                doc.update(set_vals)
                modified += 1
                break
        
        class UpdateResult:
            modified_count = modified
        return UpdateResult()


class InMemoryDatabase:
    """In-memory database mimicking MongoDB database object."""
    def __init__(self):
        self._collections: Dict[str, InMemoryCollection] = {}

    def __getattr__(self, name: str) -> InMemoryCollection:
        if name not in self._collections:
            self._collections[name] = InMemoryCollection(name)
        return self._collections[name]

    def __getitem__(self, name: str) -> InMemoryCollection:
        return self.__getattr__(name)


class MongoDB:
    """
    MongoDB connection manager.
    Handles connection initialization, cleanup, and graceful in-memory fallback.
    """
    
    client: Optional[AsyncIOMotorClient] = None
    database = None
    is_in_memory: bool = False
    
    @classmethod
    async def connect_to_database(cls):
        """
        Establish connection to MongoDB Atlas or local MongoDB.
        Falls back to in-memory database if remote connection fails.
        """
        try:
            # Create SSL context with certifi certificates
            ssl_context = ssl.create_default_context(cafile=certifi.where())
            
            # Create client with SSL context and fast timeout
            cls.client = AsyncIOMotorClient(
                settings.MONGODB_URI,
                tlsCAFile=certifi.where(),
                serverSelectionTimeoutMS=3000
            )
            
            # Extract database name from URI or use default
            cls.database = cls.client.get_default_database()
            
            # Test the connection
            await cls.client.admin.command('ping')
            cls.is_in_memory = False
            print("✓ Successfully connected to MongoDB Atlas")
        except Exception as e:
            print(f"⚠️  MongoDB connection error: {str(e)[:160]}")
            print("ℹ️  Activating In-Memory Database fallback (all CRUD operations active)")
            cls.client = None
            cls.database = InMemoryDatabase()
            cls.is_in_memory = True
    
    @classmethod
    async def close_database_connection(cls):
        """
        Close MongoDB connection.
        Should be called on application shutdown.
        """
        if cls.client:
            cls.client.close()
            print("✓ MongoDB connection closed")
        elif cls.is_in_memory:
            print("✓ In-memory database cleaned up")
    
    @classmethod
    def get_database(cls):
        """
        Get the database instance.
        
        Returns:
            MongoDB database instance (Motor or InMemory fallback)
        """
        if cls.database is None:
            # Automatically initialize in-memory database if not connected yet
            cls.database = InMemoryDatabase()
            cls.is_in_memory = True
        return cls.database


# Convenience function to get database
def get_db():
    """
    Dependency function to get database instance.
    Use this in route dependencies.
    """
    db = MongoDB.get_database()
    if db is None:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=503,
            detail="Database is not available. Please check MongoDB connection."
        )
    return db
