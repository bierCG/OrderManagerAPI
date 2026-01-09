from pydantic_settings import BaseSettings, SettingsConfigDict

class TestSettings(BaseSettings):
    DATABASE_URL: str
    DRIVER_NAME: str
    USER_NAME: str
    PASSWORD: str
    HOST: str
    PORT: str
    DATABASE: str

    JWT_KEY: str
    ALGORITHM: str
    USER_TOKEN: str
    ADMIN_TOKEN: str

    model_config = SettingsConfigDict(
        env_file='.env.tests',
        env_file_encoding='utf-8'
    )

settings = TestSettings()