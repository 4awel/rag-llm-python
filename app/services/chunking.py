from typing import List

from typing import List

def chunk_text(text: str, size: int = 800, overlap: int = 100) -> List[str]:
    if overlap >= size:
        raise ValueError("overlap должен быть меньше size")
    text = text.strip()
    chunks, start = [], 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        if end >= len(text):
            break
        start = end - overlap
    return chunks