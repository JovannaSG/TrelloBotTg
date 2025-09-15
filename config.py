from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr


class Settings(BaseSettings):
    chat_id: SecretStr
    bot_token: SecretStr
    trello_api_key: SecretStr
    trello_token: SecretStr
    trello_board_id: SecretStr
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

config = Settings()
