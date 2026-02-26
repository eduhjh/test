from __future__ import annotations

from uuid import uuid4

from fastapi import FastAPI, File, Form, HTTPException, UploadFile

from app.analysis import analyze_bytes
from app.models import PhotoRecord, ViewType
from app.store import store

app = FastAPI(title="Hair Growth Tracker API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/photos")
async def upload_photo(
    user_id: str = Form(...),
    session_id: str = Form(...),
    view_type: ViewType = Form(...),
    file: UploadFile = File(...),
) -> dict:
    payload = await file.read()
    if not payload:
        raise HTTPException(status_code=400, detail="빈 파일은 업로드할 수 없습니다.")

    photo_id = str(uuid4())
    quality_score = round(min(1.0, max(0.3, len(payload) / 250_000)), 4)

    photo_record = PhotoRecord(
        photo_id=photo_id,
        user_id=user_id,
        session_id=session_id,
        view_type=view_type,
        filename=file.filename or "unknown.jpg",
        quality_score=quality_score,
    )
    store.photos[photo_id] = photo_record

    analysis = analyze_bytes(photo_id=photo_id, payload=payload)
    store.analyses[photo_id] = analysis

    return {
        "photo": photo_record.model_dump(),
        "analysis": analysis.model_dump(),
    }


@app.get("/photos/{photo_id}")
def get_photo(photo_id: str) -> dict:
    photo = store.photos.get(photo_id)
    if not photo:
        raise HTTPException(status_code=404, detail="사진을 찾을 수 없습니다.")
    return {"photo": photo.model_dump()}


@app.get("/analysis/{photo_id}")
def get_analysis(photo_id: str) -> dict:
    analysis = store.analyses.get(photo_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="분석 결과를 찾을 수 없습니다.")
    return {"analysis": analysis.model_dump()}
