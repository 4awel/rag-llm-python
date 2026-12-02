from bson import ObjectId
from app.config import get_settings
from app.db.mongo import get_documents
from app.repositories.vector_store import get_vector_store
from app.services.chunking import chunk_text
from app.services.embeddings import get_embedder

def index_document(title: str, text: str, owner_id: str) -> dict:
    s = get_settings()
    doc_id = str(get_documents().insert_one(
        {'title': title, 'text': text, 'owner_id': owner_id}
    ).inserted_id)
    
    chunks = chunk_text(text, s.chunk_size, s.chunk_overlap)
    vectors = get_embedder().embed_passages(chunks)
    count = get_vector_store().add(doc_id, owner_id, chunks, vectors)
    
    return {'doc_id': doc_id, 'chunks_count': count}

def find_context(question: str, owner_id: str) -> list:
    query = get_embedder().embed_query(question)
    hits = get_vector_store().search(query, owner_id, get_settings().search_limit)
    ids = [ObjectId(h['doc_id']) for h in hits]
    titles = {str(d["_id"]): d["title"] for d in get_documents().find({"_id": {"$in": ids}})}
    return [{**h, "title": titles.get(h["doc_id"], "?")} for h in hits]