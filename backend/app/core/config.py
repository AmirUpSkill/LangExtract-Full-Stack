from functools import lru_cache
from pydantic_settings import BaseSettings , SettingsConfigDict 

class Settings(BaseSettings):
    """
        Loads and validates application settings fron env
    """
    # --- Application Core Settings --- 
    ENVIRONMENT: str = "dev"
    APP_NAME: str = "PRD Q&A Bot"
    DEBUG: bool = True
    # --- Gemini API KEY ---
    GEMINI_API_KEY: str
    # --- MinioDB Settings ---
    MINIO_ENDPOINT: str
    MINIO_ACCESS_KEY: str
    MINIO_SECRET_KEY: str
    MINIO_BUCKET_NAME: str
    # --- Pydantic Settings --- 
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )
@lru_cache()
def get_settings() -> Settings:
    return Settings()
# --- Application Settings ---
settings = get_settings()


