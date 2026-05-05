from typing import Any, Literal
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    role: str = Field(..., examples=["Architect"])
    message: str = Field(..., examples=["We want low cost and high sustainability"])


class ConflictResult(BaseModel):
    status: bool
    severity: Literal["High", "Medium", "Low"]


class ChatResponse(BaseModel):
    topic: str
    alignment: str
    conflict: ConflictResult
    recommendation: str
    confidence: float
    sources: list[str]
    explanation: str


class StoredInsight(BaseModel):
    role: str
    message: str
    response: ChatResponse
    pipeline_debug: dict[str, Any]


class NotificationItem(BaseModel):
    role: str
    topic: str
    severity: Literal["High", "Medium", "Low"]
    message: str
