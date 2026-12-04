import feedparser
from pytrends.request import TrendReq

# Tech, finance aur product ke liye news feeds
RSS_FEEDS = [
    "https://feeds.feedburner.com/gadgets360-latest",
    "https://www.moneycontrol.com/rss/MCtopnews.xml",
    "https://economictimes.indiatimes.com/tech/rssfeeds/13357270.cms",
]


def fetch_news_titles(limit: int = 30) -> list:
    """RSS feeds se latest headlines lata hai."""
    titles = []
    for url in RSS_FEEDS:
        feed = feedparser.parse(url)
        titles.extend(entry.title for entry in feed.entries[:10])
    return titles[:limit]


def fetch_google_trends() -> list:
    """India ke trending searches (fail hone par khaali list)."""
    try:
        pytrends = TrendReq(hl="en-IN", tz=330)
        df = pytrends.trending_searches(pn="india")
        return df[0].tolist()[:20]
    except Exception:
        return []


def pick_topic(candidates: list) -> str:
    """Claude se best topic chunwata hai jo niche se match kare."""
    import anthropic
    from config import ANTHROPIC_API_KEY, NICHE

    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
    prompt = (
        f"Niche: {NICHE}\n"
        "Neeche di gayi list mein se ek topic chuno jo is niche ke liye "
        "Facebook Reels ke liye sabse achha ho. Sirf topic ka text likho, "
        "koi aur explanation nahi.\n\n"
        + "\n".join(f"- {c}" for c in candidates)
    )
    resp = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=100,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.content[0].text.strip()


def get_topic() -> str:
    candidates = fetch_news_titles() + fetch_google_trends()
    if not candidates:
        raise RuntimeError("Koi topic candidate nahi mila. Internet ya feeds check karein.")
    return pick_topic(candidates)


if __name__ == "__main__":
    print("Chuna gaya topic:", get_topic())
