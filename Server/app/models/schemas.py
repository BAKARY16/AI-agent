"""
Pydantic models for API request/response schemas
Architecture Agent IA Autonome UVCI - BAKARY SINON
"""
from pydantic import BaseModel, Field
from typing import Optional, Literal, List
from datetime import datetime


class ChatRequest(BaseModel):
    """Chat request model"""
    message: str = Field(..., min_length=1, max_length=4000, description="User message")
    conversation_id: Optional[str] = Field(None, description="Conversation ID for context")

    class Config:
        json_schema_extra = {
            "example": {
                "message": "Explique-moi le machine learning",
                "conversation_id": "conv_123456"
            }
        }


class ChatResponse(BaseModel):
    """
    Chat response model enrichi avec metadonnees de l'agent autonome
    """
    response: str = Field(..., description="AI assistant response")
    conversation_id: str = Field(..., description="Conversation ID")
    message_id: str = Field(..., description="Unique message ID")
    model_used: str = Field(..., description="Model that generated the response")

    # Metadonnees Agent IA Autonome
    intent: Optional[str] = Field(None, description="Detected user intent")
    domain: Optional[str] = Field(None, description="Detected academic domain")
    complexity: Optional[str] = Field(None, description="Request complexity level")
    reasoning_steps: Optional[List[str]] = Field(None, description="Reasoning steps used")
    tools_used: Optional[List[str]] = Field(None, description="Agent tools activated")

    timestamp: datetime = Field(default_factory=datetime.utcnow)


class FeedbackRequest(BaseModel):
    """Feedback request model"""
    conversation_id: str = Field(..., description="Conversation ID")
    message_id: str = Field(..., description="Message ID to rate")
    feedback_type: Literal["positive", "negative"] = Field(..., description="Feedback type")
    comment: Optional[str] = Field(None, max_length=1000, description="Optional comment")


class FeedbackResponse(BaseModel):
    """Feedback response model"""
    success: bool = Field(..., description="Whether feedback was recorded")
    message: str = Field(..., description="Confirmation message")


class StatsResponse(BaseModel):
    """Statistics response model"""
    total_conversations: int = Field(..., description="Total number of conversations")
    total_messages: int = Field(..., description="Total number of messages")
    positive_feedback: int = Field(..., description="Number of positive feedbacks")
    negative_feedback: int = Field(..., description="Number of negative feedbacks")
    satisfaction_rate: float = Field(..., description="Satisfaction rate (0-1)")
    models_usage: dict = Field(..., description="Usage count per model")


class HealthResponse(BaseModel):
    """Health check response model"""
    status: Literal["healthy", "degraded", "unhealthy"] = Field(..., description="Service status")
    version: str = Field(..., description="API version")
    model_status: dict = Field(..., description="Model availability status")
    agent_modules: Optional[dict] = Field(None, description="Agent modules status")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
