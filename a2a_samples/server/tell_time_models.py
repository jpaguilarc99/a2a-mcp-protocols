from pydantic import BaseModel
from typing import List, Dict, Any

class MessagePart(BaseModel):
    text: str

class Message(BaseModel):
    role: str
    parts: List[MessagePart]

class TaskPayload(BaseModel):
    id: str
    message: Message