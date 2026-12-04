import requests
from config import FB_PAGE_ID, FB_PAGE_ACCESS_TOKEN

GRAPH_URL = "https://graph.facebook.com/v21.0"


def upload_video(video_path: str, title: str, description: str) -> str:
    """Facebook Page par video upload karta hai aur post ID return karta hai."""
    url = f"{GRAPH_URL}/{FB_PAGE_ID}/videos"
    params = {
        "access_token": FB_PAGE_ACCESS_TOKEN,
        "title": title,
        "description": description,
    }
    with open(video_path, "rb") as f:
        files = {"source": f}
        resp = requests.post(url, params=params, files=files, timeout=600)

    resp.raise_for_status()
    return resp.json().get("id", "")
