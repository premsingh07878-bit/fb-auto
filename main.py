import json
import os
from config import OUTPUT_DIR
from research import get_topic
from script_gen import generate_script
from voice import make_voiceover
from video_maker import build_video
from uploader import upload_video


def run_pipeline(upload: bool = False) -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 1. Topic
    topic = get_topic()
    print("Topic:", topic)

    # 2. Script
    script = generate_script(topic)
    with open(os.path.join(OUTPUT_DIR, "last_script.json"), "w", encoding="utf-8") as f:
        json.dump(script, f, ensure_ascii=False, indent=2)

    # 3. Voiceover
    full_text = " ".join([script["hook"]] + script["lines"] + [script["cta"]])
    voice_path = make_voiceover(full_text, os.path.join(OUTPUT_DIR, "voice.mp3"))

    # 4. Video
    video_path = os.path.join(OUTPUT_DIR, "final.mp4")
    queries = ["technology", "smartphone", "money", "city night"]
    build_video(script, voice_path, video_path, queries)

    # 5. Upload (UPLOAD=1 set ho tabhi)
    if upload:
        description = f"{script['caption']}\n\n{' '.join(script['hashtags'])}"
        post_id = upload_video(video_path, title=script["hook"][:90], description=description)
        print("Uploaded, post ID:", post_id)
    else:
        print("Upload skip kiya gaya. Video ready hai:", video_path)

    return video_path


if __name__ == "__main__":
    run_pipeline(upload=os.getenv("UPLOAD", "0") == "1")
