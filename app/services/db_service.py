from app.database.connection import get_db
from app.services.logging_service import logger

def save_audio_db(text, lang, filename, full_url):
    try:
        db = get_db()
        cursor = db.cursor()

        query = "INSERT INTO audio_files(input_text,language,file_name,file_url) VALUES (%s,%s,%s,%s)"
        cursor.execute(query, (text, lang, filename, full_url))
        db.commit()
        cursor.close()
        db.close()

    except Exception as e:
        logger.error(f"DB insert error: {str(e)}")
