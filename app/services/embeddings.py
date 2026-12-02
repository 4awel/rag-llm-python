from functools import lru_cache
from typing import List
from sentence_transformers import SentenceTransformer
from app.config import get_settings

# text здесь нарезан уже и преставлен ввиде чанков поэтому chanks list
class EmbeddingService:
    def __init__(self, model_name: str):
        self.model = SentenceTransformer(model_name)
    
    def _encode(self, chunks: List[str], prefix: str) -> List[List[float]]:
        self.model.encode(
            [f'{prefix}: {c}' for c in chunks], normalize_embeddings=True
        ).tolist()
        
    def embed_passages(self, chunks: List[str]) -> List[List[float]]:
        return self._encode(chunks, 'passages')
    
    def embed_query(self, text: str) -> List[List[float]]:
        return self._encode(text, 'query')[0]
    
@lru_cache
def get_embedder() -> EmbeddingService:
    return EmbeddingService(get_settings().embeaddings_model)
    
    