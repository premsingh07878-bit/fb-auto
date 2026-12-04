import requests
from config import FB_PAGE_ID, FB_PAGE_ACCESS_TOKEN

GRAPH_URL = "https://graph.facebook.com/v21.0"


def get_video_insights(video_id: str) -> dict:
    """Video ke insights lata hai. Metric names Meta ke current docs se verify karein."""
    url = f"{GRAPH_URL}/{video_id}/video_insights"
    params = {
        "access_token": FB_PAGE_ACCESS_TOKEN,
        "metric": "total_video_views",
    }
    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    return r.json()


def get_recent_videos(limit: int = 10) -> list:
    """Page ki latest videos ki list (ID, title, time)."""
    url = f"{GRAPH_URL}/{FB_PAGE_ID}/videos"
    params = {
        "access_token": FB_PAGE_ACCESS_TOKEN,
        "fields": "id,title,created_time",
        "limit": limit,
    }
    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    return r.json().get("data", [])


if __name__ == "__main__":
    for v in get_recent_videos():
        try:
            stats = get_video_insights(v["id"])
        except requests.HTTPError as e:
            stats = {"error": str(e)}
        print(v.get("created_time"), "|", v.get("title", "")[:50], "|", stats)
