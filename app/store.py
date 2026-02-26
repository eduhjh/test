from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict

from app.models import AnalysisResult, PhotoRecord


@dataclass
class InMemoryStore:
    photos: Dict[str, PhotoRecord] = field(default_factory=dict)
    analyses: Dict[str, AnalysisResult] = field(default_factory=dict)


store = InMemoryStore()
