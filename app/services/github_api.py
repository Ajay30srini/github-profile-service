import requests
from fastapi import HTTPException

def fetch_github_profile(username: str):
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url, timeout=5)

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="GitHub user not found")

    data = response.json()

    return {
        "username": data["login"],
        "github_id": data["id"],
        "public_repos": data["public_repos"],
        "followers": data["followers"],
        "following": data["following"],
        "profile_url": data["html_url"],
    }
