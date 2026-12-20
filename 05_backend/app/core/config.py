# app/core/config.py
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict
import os

class Settings(BaseSettings):

    # 指定環境變數檔案和編碼
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8"
    )

    PROJECT_NAME: str = "Music API"
    VERSION: str = "1.0.0"
    API_STR: str = "/api"

    # 從環境變數讀取資料庫憑證
    DATABASE_USERNAME: str
    DATABASE_PASSWORD: str
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 5432
    DATABASE_NAME: str = "music_database"
    VECTOR_DATABASE_PATH: str = os.getenv("VECTOR_DATABASE_PATH")
    VECTOR_DATABASE_API_KEY: str = os.getenv("VECTOR_DATABASE_API_KEY")
    COLLECTION_NAME_SONG: str = "song_features"
    COLLECTION_NAME_USER_HISTORY: str = "user_song_vectors"

    # 動態構建 DATABASE_URL
    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql://"
            f"{self.DATABASE_USERNAME}:{self.DATABASE_PASSWORD}@"
            f"{self.DATABASE_HOST}:{self.DATABASE_PORT}/"
            f"{self.DATABASE_NAME}"
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
