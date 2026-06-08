from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict
)


class Settings(BaseSettings):
    
    model_config = SettingsConfigDict(
        env_file=".env"
    )

    openai_api_key: str

    model_name: str = ("gpt-4.1-mini")

    app_name: str = ("L1 Chatbot")

settings = Settings()