from __future__ import annotations

from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field


class ViewType(str, Enum):
    front = "front"
    left = "left"
    right = "right"
    top = "top"


class PhotoRecord(BaseModel):
    photo_id: str
    user_id: str
    session_id: str
    view_type: ViewType
    filename: str
    uploaded_at: datetime = Field(default_factory=datetime.utcnow)
    quality_score: float


class AnalysisResult(BaseModel):
    photo_id: str
    density_index: float
    scalp_exposure_ratio: float
    confidence_score: float
    summary: str
