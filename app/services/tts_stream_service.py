import os
import base64
import uuid
from sarvamai import AsyncSarvamAI, AudioOutput, EventResponse
from app.services.logging_service import logger

async def stream_tts(text: str, filename=None):
    try:
        client = AsyncSarvamAI(api_subscription_key=os.getenv("SARVAM_API_KEY"))

        if filename is None:
            filename = str(uuid.uuid4()) + ".mp3"

        filepath = f"app/static/audio/{filename}"

        async with client.text_to_speech_streaming.connect(
            model="bulbul:v2",
            send_completion_event=True
        ) as ws:
            await ws.configure(
                target_language_code="hi-IN",
                speaker="anushka",
            )

            await ws.convert(text)
            await ws.flush()

            with open(filepath, "wb") as f:
                async for message in ws:
                    if isinstance(message, AudioOutput):
                        audio_chunk = base64.b64decode(message.data.audio)
                        f.write(audio_chunk)
                    elif isinstance(message, EventResponse):
                        if message.data.event_type == "final":
                            break

        logger.info(f"MP3 saved at {filepath}")
        return filename

    except Exception as e:
        logger.error(f"TTS streaming error: {str(e)}")
        return None
