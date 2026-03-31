import os
import uuid
import numpy as np
from pathlib import Path
from TTS.api import TTS
from app.config import settings

_tts_instance: TTS | None = None


def get_tts() -> TTS:
    global _tts_instance
    if _tts_instance is None:
        _tts_instance = TTS(model_name=settings.tts_model, gpu=False)
    return _tts_instance


def generate_audio(text: str, language: str = "en") -> str:
    """Generate audio file from text, return file path."""
    tts = get_tts()
    os.makedirs(settings.output_dir, exist_ok=True)

    filename = f"{uuid.uuid4()}.wav"
    output_path = os.path.join(settings.output_dir, filename)

    tts.tts_to_file(text=text, file_path=output_path, language=language)
    return output_path


def generate_audio_with_timestamps(text: str, language: str = "en") -> dict:
    """Generate audio with word-level timestamps for subtitle sync."""
    tts = get_tts()
    os.makedirs(settings.output_dir, exist_ok=True)

    filename = f"{uuid.uuid4()}.wav"
    output_path = os.path.join(settings.output_dir, filename)

    # Generate audio
    tts.tts_to_file(text=text, file_path=output_path, language=language)

    # Estimate word timestamps based on audio duration
    # XTTS doesn't provide native word timestamps, so we estimate
    import wave
    with wave.open(output_path, "r") as wf:
        frames = wf.getnframes()
        rate = wf.getframerate()
        duration = frames / float(rate)

    words = text.split()
    timestamps = estimate_word_timestamps(words, duration)

    # Read audio as hex for transport
    with open(output_path, "rb") as f:
        audio_hex = f.read().hex()

    return {
        "audio_path": output_path,
        "audio_hex": audio_hex,
        "duration": duration,
        "timestamps": timestamps,
    }


def estimate_word_timestamps(words: list[str], total_duration: float) -> list[dict]:
    """Estimate word timestamps proportionally by character length."""
    total_chars = sum(len(w) for w in words)
    if total_chars == 0:
        return []

    timestamps = []
    current_time = 0.0

    for word in words:
        word_duration = (len(word) / total_chars) * total_duration
        timestamps.append({
            "word": word,
            "start": round(current_time, 3),
            "end": round(current_time + word_duration, 3),
        })
        current_time += word_duration

    return timestamps
