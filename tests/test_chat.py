from unittest.mock import patch
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@patch(
    "app.service.ChatService.get_response"
)
def test_chat(
    mock_response
):

    mock_response.return_value = (
        "Hello User"
    )

    response = client.post(
        "/chat",
        json={
            "message": "Hi"
        }
    )

    assert response.status_code == 200

    assert response.json() == {
        "response": "Hello User"
    }