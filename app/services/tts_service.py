import requests
import os
from app.services.logging_service import logger

def generate_voice(text: str, lang="hi-IN", speaker="anushka"):
    try:
        url = "https://api.sarvam.ai/api/v1/tts"
        headers = {
            "API_SUBSCRIPTION_KEY": os.getenv("SARVAM_API_KEY"),
            "Content-Type": "application/json"
        }
        payload = {
            "input": text,
            "model": "bulbul:v2",
            "speaker": speaker,
            "target_language_code": lang
        }

        res = requests.post(url, json=payload, headers=headers)
        res.raise_for_status()  # raises error if HTTP != 200

        return res.content  # audio bytes returned directly from Sarvam

    except Exception as e:
        logger.error(f"TTS error: {str(e)}")
        return None

def save_audio_file(audio_bytes):
    import uuid

    filename = str(uuid.uuid4()) + ".mp3"
    filepath = f"app/static/audio/{filename}"

    with open(filepath, "wb") as f:
        f.write(audio_bytes)

    return filename
