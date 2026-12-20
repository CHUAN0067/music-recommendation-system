# app/core/config.py
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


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
    VECTOR_DATABASE_PATH: str = "https://4aa8dd41-0c15-4454-8adc-50a1f8df0fad.us-west-2-0.aws.cloud.qdrant.io"
    VECTOR_DATABASE_API_KEY: str = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIiwic3ViamVjdCI6ImFwaS1rZXk6MTk4ZjJhMGQtNjNhYS00MWI0LTgyNWUtMzhmZmNkODcwY2FhIn0._cHCw1YOiDtoRb8F3Pla365S-du_36O46_fWW6XuQCk"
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
