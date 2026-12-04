import os
import shutil
import sys
import requests

REQUIRED_ENV = ["ANTHROPIC_API_KEY", "FB_PAGE_ID", "FB_PAGE_ACCESS_TOKEN"]
OPTIONAL_ENV = ["PEXELS_API_KEY"]
MODULES = ["anthropic", "requests", "gtts", "moviepy", "feedparser", "pytrends", "schedule"]
BINARIES = ["ffmpeg", "convert"]  # convert = ImageMagick


def check(label: str, ok: bool, hint: str = "") -> bool:
    print(("[OK]  " if ok else "[FAIL]"), label, "" if ok else f"-> {hint}")
    return ok


def main() -> int:
    results = []

    print("== Environment variables ==")
    for var in REQUIRED_ENV:
        results.append(check(var, bool(os.getenv(var)), "export karein"))
    for var in OPTIONAL_ENV:
        check(f"{var} (optional)", bool(os.getenv(var)), "nahi hai, plain background use hoga")

    print("\n== Python packages ==")
    for mod in MODULES:
        try:
            __import__(mod)
            results.append(check(mod, True))
        except ImportError:
            results.append(check(mod, False, "pip install -r requirements.txt"))

    print("\n== System tools ==")
    for b in BINARIES:
        results.append(check(b, shutil.which(b) is not None, f"{b} install karein"))

    print("\n== Facebook Page token ==")
    page_id = os.getenv("FB_PAGE_ID")
    token = os.getenv("FB_PAGE_ACCESS_TOKEN")
    if page_id and token:
        try:
            r = requests.get(
                f"https://graph.facebook.com/v21.0/{page_id}",
                params={"access_token": token, "fields": "id,name"},
                timeout=20,
            )
            ok = r.status_code == 200
            detail = r.json().get("name", "") if ok else r.text[:200]
            results.append(check(f"Page access: {detail}", ok, "token ya Page ID check karein"))
        except requests.RequestException as e:
            results.append(check("Graph API reachable", False, str(e)))
    else:
        results.append(check("Facebook check", False, "pehle env variables set karein"))

    print()
    if all(results):
        print("Sab theek hai. python main.py chalaein.")
        return 0
    print("Kuch cheezein theek nahi hain. Upar FAIL wali lines dekhein.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
