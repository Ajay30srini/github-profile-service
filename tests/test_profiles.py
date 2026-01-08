def test_create_profile(client):
    payload = {
        "username": "octocat",
        "notes": "Test profile",
        "tags": ["test", "github"]
    }

    response = client.post("/profiles", json=payload)

    assert response.status_code == 201
    data = response.json()

    assert data["username"] == "octocat"
    assert "github_id" in data
    assert "public_repos" in data
    assert "followers" in data


def test_get_profile(client):
    response = client.get("/profiles/octocat")

    assert response.status_code == 200
    assert response.json()["username"] == "octocat"
