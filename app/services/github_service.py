import requests
from fastapi import HTTPException

GITHUB_API_URL = "https://api.github.com/users/{username}/gists"

async def get_user_gists(username: str):
    url = GITHUB_API_URL.format(username=username)
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        gists_data = response.json()
        gists = []
        for gist in gists_data:
            gists.append({
                "id": gist["id"],
                "description": gist["description"],
                "url": gist["html_url"],
                "files": list(gist["files"].keys())
            })
        return gists
    elif response.status_code == 404:
        raise HTTPException(status_code=404, detail="User not found")
    else:
        raise HTTPException(status_code=response.status_code, detail="Error fetching gists")

