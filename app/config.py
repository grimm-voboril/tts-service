from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    tts_model: str = "tts_models/multilingual/multi-dataset/xtts_v2"
    output_dir: str = "./output"

    class Config:
        env_file = ".env"


settings = Settings()
