# TTS Service

Local Text-to-Speech service using Coqui TTS (XTTS-v2).

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
```

The XTTS-v2 model will be downloaded automatically on first run.

## Run

```bash
uvicorn app.main:app --reload --port 8002
```

## Endpoints

- `GET /health` - Health check
- `POST /tts/generate` - Generate audio file from text
- `POST /tts/generate-with-timestamps` - Generate audio with word-level timestamps
