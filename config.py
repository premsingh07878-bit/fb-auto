import os

# API keys: environment variables se lein, code mein seedhe mat likhein
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
FB_PAGE_ID = os.getenv("FB_PAGE_ID")
FB_PAGE_ACCESS_TOKEN = os.getenv("FB_PAGE_ACCESS_TOKEN")

# Video settings
NICHE = "tech, finance, product"
LANGUAGE = "Hinglish"
TARGET_DURATION_SEC = 45  # Reels-style
OUTPUT_DIR = "output"
