from fastapi import FastAPI, HTTPException, Security, status
from fastapi.security import APIKeyHeader
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import yt_dlp
import os

app = FastAPI(title="YouTube Info API", version="1.0.0")

API_KEY_HEADER = APIKeyHeader(name="Authorization", auto_error=False)
API_KEY = os.getenv("API_KEY", "your-secret-token-here")


class VideoURLRequest(BaseModel):
    url: str


async def verify_api_key(api_key: str = Security(API_KEY_HEADER)):
    """Verify the API key from the Authorization header"""
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing API key",
        )

    # Support both "Bearer token" and "token" formats
    if api_key.startswith("Bearer "):
        api_key = api_key[7:]

    if api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
        )
    return api_key


@app.get("/")
async def index():
    """API information endpoint (no authentication required)"""
    return {
        "message": "YouTube Info API",
        "endpoints": {
            "/info": 'POST - Fetch video info (body: {"url": "youtube_url"})',
            "/info/{video_id}": "GET - Fetch video info by ID",
        },
    }


@app.post("/info")
async def get_info_post(
    request: VideoURLRequest,
    api_key: str = Security(verify_api_key)
):
    """
    Fetch video info from URL in POST body
    Expected body: {"url": "https://www.youtube.com/watch?v=..."}
    """
    info = fetch_video_info(request.url)

    return JSONResponse(
        content=info,
        status_code=200,
        headers={'Cache-Control': 'max-age=3600'}
    )


@app.get("/info/{video_id}")
async def get_info_by_id(
    video_id: str,
    api_key: str = Security(verify_api_key)
):
    """
    Fetch video info by video ID
    Example: /info/dQw4w9WgXcQ
    """
    url = f"https://www.youtube.com/watch?v={video_id}"
    info = fetch_video_info(url)

    return JSONResponse(
        content=info,
        status_code=200,
        headers={'Cache-Control': 'max-age=3600'}
    )


def fetch_video_info(url: str):
    """
    Fetch video info using yt-dlp and return all info as JSON
    """
    try:
        ydl_opts = {
            "quiet": True,
            "no_warnings": True,
            "extract_flat": False,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return info

    except yt_dlp.utils.DownloadError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")
