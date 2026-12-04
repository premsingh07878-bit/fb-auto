from gtts import gTTS


def make_voiceover(text: str, out_path: str, lang: str = "hi") -> str:
    """Script text se MP3 voiceover banata hai. Hinglish ke liye lang='hi' sahi rehta hai."""
    tts = gTTS(text=text, lang=lang, slow=False)
    tts.save(out_path)
    return out_path
