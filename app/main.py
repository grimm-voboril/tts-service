from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from app.tts_engine import generate_audio, generate_audio_with_timestamps

app = FastAPI(title="TTS Service", version="1.0.0")


class TTSRequest(BaseModel):
    text: str
    language: str = "en"
    voice: str = "default"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tts/generate")
def tts_generate(request: TTSRequest):
    try:
        output_path = generate_audio(request.text, language=request.language)
        return FileResponse(output_path, media_type="audio/wav", filename="tts.wav")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/tts/generate-with-timestamps")
def tts_generate_with_timestamps(request: TTSRequest):
    try:
        result = generate_audio_with_timestamps(request.text, language=request.language)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
