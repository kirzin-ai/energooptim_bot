from aiogram import Router, F
from aiogram.types import Message, KeyboardButton, ReplyKeyboardMarkup

router = Router()


@router.message(F.text == "/start")
async def cmd_start(message: Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="📝 Создать КП")]],
        resize_keyboard=True,
    )
    await message.answer(
        "Привет! Я помогу за 1–2 минуты собрать коммерческое предложение "
        "для продукта «ЭнергоОптим» под конкретного клиента.\n\n"
        "Нажми «📝 Создать КП», чтобы начать.",
        reply_markup=kb,
    )
