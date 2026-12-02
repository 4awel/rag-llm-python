from functools import lru_cache
from pymongo import MongoClient
from pymongo.collection import Collection
from app.config import get_settings

@lru_cache
def get_mongo_client() -> MongoClient:
    return MongoClient(get_settings().mongo_url)

def get_documents() -> Collection:
    settings = get_settings()
    return get_mongo_client()[settings.mongo_db]["documents"]
    
