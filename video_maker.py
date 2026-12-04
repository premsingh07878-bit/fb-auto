import os
import requests
from moviepy.editor import (
    ColorClip,
    CompositeVideoClip,
    TextClip,
    AudioFileClip,
    VideoFileClip,
    concatenate_videoclips,
)
from config import OUTPUT_DIR

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
WIDTH, HEIGHT = 1080, 1920  # vertical Reels format


def fetch_clip(query: str, out_path: str):
    """Pexels se ek chhota vertical video download karta hai. Key na ho to None."""
    if not PEXELS_API_KEY:
        return None
    headers = {"Authorization": PEXELS_API_KEY}
    r = requests.get(
        "https://api.pexels.com/videos/search",
        headers=headers,
        params={"query": query, "orientation": "portrait", "per_page": 1},
        timeout=30,
    )
    r.raise_for_status()
    videos = r.json().get("videos", [])
    if not videos:
        return None
    file_url = min(
        videos[0]["video_files"], key=lambda f: abs(f["height"] - 1920)
    )["link"]
    with requests.get(file_url, stream=True, timeout=120) as dl:
        dl.raise_for_status()
        with open(out_path, "wb") as f:
            for chunk in dl.iter_content(chunk_size=1 << 20):
                f.write(chunk)
    return out_path


def make_background(query: str, duration: float, idx: int):
    """Stock clip mile to use lo, warna plain dark background."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, f"bg_{idx}.mp4")
    clip_path = fetch_clip(query, path)
    if clip_path:
        clip = VideoFileClip(clip_path).without_audio()
        clip = clip.resize(height=HEIGHT)
        clip = clip.crop(x_center=clip.w / 2, width=WIDTH, height=HEIGHT)
        return clip.loop(duration=duration) if clip.duration < duration else clip.subclip(0, duration)
    return ColorClip(size=(WIDTH, HEIGHT), color=(15, 15, 25), duration=duration)


def build_video(script: dict, voice_path: str, out_path: str, queries: list) -> str:
    """Script lines + voiceover ko ek vertical video mein jodta hai."""
    audio = AudioFileClip(voice_path)
    lines = [script["hook"]] + script["lines"] + [script["cta"]]
    per_line = audio.duration / len(lines)

    scenes = []
    for i, line in enumerate(lines):
        query = queries[i % len(queries)]
        bg = make_background(query, per_line, i)
        txt = (
            TextClip(
                line,
                fontsize=64,
                color="white",
                font="DejaVu-Sans-Bold",
                method="caption",
                size=(WIDTH - 140, None),
                align="center",
            )
            .set_position("center")
            .set_duration(per_line)
        )
        scenes.append(CompositeVideoClip([bg, txt], size=(WIDTH, HEIGHT)).set_duration(per_line))

    video = concatenate_videoclips(scenes, method="compose").set_audio(audio)
    video.write_videofile(out_path, fps=30, codec="libx264", audio_codec="aac")
    return out_path
