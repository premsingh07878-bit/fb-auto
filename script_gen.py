import json


def generate_script(topic: str = "") -> dict:
    """Free mode: script manual_script.json se padhta hai."""
    with open("manual_script.json", encoding="utf-8") as f:
        return json.load(f)
