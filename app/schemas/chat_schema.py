from typing import List
from pydantic import BaseModel, Field

class Meassage(BaseModel):
    role: str = Field(pattern="^(system|user|assistant)$")
    content: str = Field(min_length=1, max_length=1000)
    
class ChatRequest(BaseModel):
    messages: List[Meassage] = Field(min_length=1, max_length=50)
    
class ChatResponse(BaseModel):
    answer: str