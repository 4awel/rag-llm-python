from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    
    llm_api_key: str
    llm_url: str
    llm_model: str
    
    cors_origin: str = "*" or "http://localhost:3000,http://localhost:5173"
    
    mongo_url: str = "mongodb://localhost:27017"
    mongo_db: str = "rag-db"
    
    milvus_url: str = "./rag.db"
    milvus_collection: str = "chunks"
    
    embeaddings_model: str = "text-embedding-3-large"
    embeading_dim: int = 3072
    
    chunk_size: int = 800
    chunk_overlap: int = 100
    search_limit: int = 4


@lru_cache
def get_settings() -> Settings:
    return Settings()
    