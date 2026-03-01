import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class BotConfig:
    bot_token: str
    openai_api_key: str


def load_config() -> BotConfig:
    bot_token = os.getenv("BOT_TOKEN")
    openai_api_key = os.getenv("OPENAI_API_KEY")

    if not bot_token:
        raise RuntimeError("Не указан BOT_TOKEN в переменных окружения")
    if not openai_api_key:
        raise RuntimeError("Не указан OPENAI_API_KEY в переменных окружения")

    return BotConfig(
        bot_token=bot_token,
        openai_api_key=openai_api_key,
    )
