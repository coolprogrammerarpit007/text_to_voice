from fastapi import APIRouter
from app.models.request_model import TextInput
from app.services.tts_stream_service import stream_tts
from app.services.db_service import save_audio_db
from app.api.response_format import success_response, error_response
from app.services.logging_service import logger
import os

router = APIRouter()

@router.post("/api/convert-text")
async def convert_text(request: TextInput):
    try:
        text = request.text

        if not text or len(text) < 2:
            return error_response("Invalid text")

        filename = await stream_tts(text)

        if filename is None:
            return error_response("Unable to generate voice")

        full_url = f"{os.getenv('BASE_URL')}/static/audio/{filename}"

        save_audio_db(text, "hi-IN", filename, full_url)

        return success_response("Successfully voice converted", {
            "audio_url": full_url
        })

    except Exception as e:
        logger.error(f"API error: {str(e)}")
        return error_response("Internal server error")
