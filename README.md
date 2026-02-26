# Hair Growth Tracker (MVP Start)

사진 업로드 기반 머리카락 성장 점검 앱의 초기 백엔드 골격입니다.

## 실행
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## 주요 엔드포인트
- `GET /health`: 헬스체크
- `POST /photos`: 사진 업로드 + 즉시 분석(데모)
- `GET /photos/{photo_id}`: 사진 메타 조회
- `GET /analysis/{photo_id}`: 분석 결과 조회

## 테스트
```bash
pytest
```
