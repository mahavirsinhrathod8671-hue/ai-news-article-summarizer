from pathlib import Path
from gtts import gTTS

def make_audio(text: str) -> str:
    output = Path("briefly_summary.mp3")
    gTTS(text=text, lang="en", slow=False).save(str(output))
    return str(output)
