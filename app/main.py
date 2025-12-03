from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.routes_tts import router

app = FastAPI()

# for serving audio files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(router)


