import json
import anthropic
from config import ANTHROPIC_API_KEY, NICHE, LANGUAGE, TARGET_DURATION_SEC

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

SYSTEM_PROMPT = f"""
Tum ek short-video scriptwriter ho jo {NICHE} niche ke liye {LANGUAGE} mein
Facebook Reels-style scripts likhte ho.

Rules:
- Total length lagbhag {TARGET_DURATION_SEC} seconds ki ho.
- Pehli line ek strong hook ho jo 3 second mein attention khinche.
- 3-4 clear points do, har point ek chhoti line mein.
- Aakhir mein CTA ho (follow ya comment karein).
- Finance mein koi guaranteed returns ya specific stock tip mat do. Content educational rakho.
- Bolne mein natural Hinglish ho, jaise log baat karte hain.

Output SIRF valid JSON mein do, koi extra text nahi:
{{
  "hook": "...",
  "lines": ["...", "..."],
  "cta": "...",
  "caption": "...",
  "hashtags": ["#...", "#..."]
}}
"""


def generate_script(topic: str) -> dict:
    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Topic: {topic}"}],
    )
    text = response.content[0].text.strip()
    # Kabhi kabhi model ```json fences laga deta hai, unhe hata dein
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)


if __name__ == "__main__":
    script = generate_script("UPI se paise bhejne ke 3 hidden charges kya hote hain")
    print(json.dumps(script, ensure_ascii=False, indent=2))
