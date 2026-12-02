from functools import lru_cache
from typing import List
from pymilvus import MilvusClient
from app.config import get_settings

def _safe(value: str) -> str:
    if not value.replace("-", "").replace("_", "").isalnum():
        raise ValueError("Недопустимый идентификатор")
    return value

class VectorStore:
    def __init__(self, client: MilvusClient, collection: str, dim: int):
        self.client = client
        self.collection = collection
        if not client.has_collection(collection):
            client.create_collection(
                collection_name=collection, dim=dim, auto_id=True
            )
            
    def add(
        self,
        doc_id: str,
        owner_id: str,
        chunks: List[str],
        vectors: List[List[float]]
    ) -> int:
        rows = [
            { 'vector': v, 'doc_id': doc_id, 'owner_id': owner_id, 'chunk_index': i, 'text': c }
            for i, (v, c) in enumerate(zip(vectors, chunks))
        ]
        
        self.client.insert(self.collection, rows)
        return len(rows)
        
        
    def search(self, vectors: List[float], owner_id: str, limit: int) -> List[dict]:
        response = self.client.search(
            self.collection,
            data=[vectors],
            limit=limit,
            filter=f'owner_id == {_safe(owner_id)}',
            output_fields=["doc_id", "chunk_index", "text"]
        )
        
        return [{**h['entity'], 'score': h['distance']} for h in response[0]]
    
    def delete_document(self, doc_id: str) -> None:
        self.client.delete(self.collection, filter=f'doc_id == {doc_id}')
        
@lru_cache
def get_vector_store() -> VectorStore:
    s = get_settings()
    return VectorStore(MilvusClient(s.milvus_url), s.milvus_collection, s.embeading_dim)