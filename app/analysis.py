from __future__ import annotations

from hashlib import sha256

from app.models import AnalysisResult


def _normalized(value: int, minimum: float, maximum: float) -> float:
    span = maximum - minimum
    return round(minimum + (value / 255) * span, 4)


def analyze_bytes(photo_id: str, payload: bytes) -> AnalysisResult:
    digest = sha256(payload).digest()

    density_index = _normalized(digest[0], 0.35, 0.95)
    scalp_exposure_ratio = _normalized(digest[1], 0.05, 0.45)
    confidence_score = _normalized(digest[2], 0.5, 0.98)

    trend_hint = "유지"
    if density_index > 0.75:
        trend_hint = "개선"
    elif density_index < 0.5:
        trend_hint = "악화"

    return AnalysisResult(
        photo_id=photo_id,
        density_index=density_index,
        scalp_exposure_ratio=scalp_exposure_ratio,
        confidence_score=confidence_score,
        summary=f"현재 상태는 {trend_hint} 경향으로 추정됩니다.",
    )
