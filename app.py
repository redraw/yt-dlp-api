from chalice import Chalice, Response, BadRequestError
import yt_dlp

app = Chalice(app_name="yt-dlp-api")


@app.route("/", api_key_required=True)
def index():
    return {
        "message": "YouTube Info API",
        "endpoints": {
            "/info": 'POST - Fetch video info (body: {"url": "youtube_url"})',
            "/info/{video_id}": "GET - Fetch video info by ID",
        },
    }


@app.route("/info", methods=["POST"], api_key_required=True)
def get_info_post():
    """
    Fetch video info from URL in POST body
    Expected body: {"url": "https://www.youtube.com/watch?v=..."}
    """
    request = app.current_request
    body = request.json_body

    if not body or "url" not in body:
        raise BadRequestError('Missing "url" field in request body')

    url = body["url"]
    return fetch_video_info(url)


@app.route("/info/{video_id}", api_key_required=True)
def get_info_by_id(video_id):
    """
    Fetch video info by video ID
    Example: /info/dQw4w9WgXcQ
    """
    url = f"https://www.youtube.com/watch?v={video_id}"
    return fetch_video_info(url)


def fetch_video_info(url):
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
        return Response(body={"error": str(e)}, status_code=400)
    except Exception as e:
        return Response(body={"error": f"An error occurred: {str(e)}"}, status_code=500)
