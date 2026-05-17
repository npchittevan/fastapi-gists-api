from fastapi import FastAPI, HTTPException
from app.services.github_service import get_user_gists

app = FastAPI(
    title="GitHub Gists API",
    version="1.0.0"
)

@app.get("/gists/{username}")
async def fetch_gists(username: str):
    try:
        gists = await get_user_gists(username)
         
        return {
                "username": username,
                "count": len(gists),
                "gists": gists
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    