from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str
    DRIVER_NAME: str
    USER_NAME: str
    PASSWORD: str
    HOST: str
    PORT: str
    DATABASE: str

    JWT_KEY: str
    ALGORITHM: str

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8'
    )

settings = Settings()