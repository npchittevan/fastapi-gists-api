from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)

mock_response = [
    {
        "id": "123",
        "description": "Sample gist",
        "html_url": "https://gist.github.com/sample",
        "files": {"file1.txt": {"filename": "file1.txt"}}
    }
]

@patch("app.services.github_service.requests.get")
def test_fetch_gists_success(mock_get):

    class MockGitHubResponse:
        status_code = 200

        def json(self):
            return mock_response

    mock_get.return_value = MockGitHubResponse()

    response = client.get("/gists/octocat")

    assert response.status_code == 200

    data = response.json()

    assert data["username"] == "octocat"
    assert data["count"] == 1
    assert len(data["gists"]) == 1

    gist = data["gists"][0]
    assert gist["id"] == "123"
    assert gist["description"] == "Sample gist"
    assert gist["url"] == "https://gist.github.com/sample"
    assert isinstance(gist["files"], list)
    assert gist["files"] == ["file1.txt"]