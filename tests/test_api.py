from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_upload_and_fetch_analysis() -> None:
    upload_response = client.post(
        "/photos",
        data={
            "user_id": "user-1",
            "session_id": "session-1",
            "view_type": "front",
        },
        files={"file": ("sample.jpg", b"sample-image-bytes", "image/jpeg")},
    )
    assert upload_response.status_code == 200

    body = upload_response.json()
    photo_id = body["photo"]["photo_id"]

    photo_response = client.get(f"/photos/{photo_id}")
    assert photo_response.status_code == 200
    assert photo_response.json()["photo"]["photo_id"] == photo_id

    analysis_response = client.get(f"/analysis/{photo_id}")
    assert analysis_response.status_code == 200
    assert analysis_response.json()["analysis"]["photo_id"] == photo_id
