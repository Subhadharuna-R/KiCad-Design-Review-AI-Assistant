
from pydantic import BaseModel
from typing import List, Optional, Dict, Any


class AskRequest(BaseModel):
    question: str


class Component(BaseModel):
    reference: str
    value: Optional[str] = None
    footprint: Optional[str] = None
    datasheet: Optional[str] = None
    quantity: int = 1


class BOMResponse(BaseModel):
    project_name: str
    total_unique_parts: int
    total_components: int
    components: List[Dict[str, Any]]


class ReviewResponse(BaseModel):
    project_name: str
    issues: List[Dict[str, Any]]
    ai_review: str


class AskResponse(BaseModel):
    question: str
    answer: str
