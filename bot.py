import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import asyncio
from aiogram import Bot, Dispatcher
from config import load_config
from handlers import start, questionnaire


async def main():
    config = load_config()
    bot = Bot(token=config.bot_token, parse_mode="HTML")
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(questionnaire.router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
