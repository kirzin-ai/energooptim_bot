from aiogram import Router, F
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    Message,
    ReplyKeyboardRemove,
    KeyboardButton,
    ReplyKeyboardMarkup,
)

from services.calculator import calculate_economics
from services.ai_generator import generate_proposal

router = Router()


class KPForm(StatesGroup):
    company_name = State()
    dc_description = State()
    equipment_info = State()
    region_and_tariff = State()
    current_monthly_cost = State()
    client_focus = State()
    confirm = State()


@router.message(F.text == "📝 Создать КП")
async def start_kp(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Давай подготовим КП.\n\n"
        "Шаг 1/6: Введите название компании клиента:",
        reply_markup=ReplyKeyboardRemove(),
    )
    await state.set_state(KPForm.company_name)


@router.message(KPForm.company_name)
async def process_company_name(message: Message, state: FSMContext):
    await state.update_data(company_name=message.text.strip())
    await message.answer(
        "Шаг 2/6: Опишите ЦОД клиента.\n"
        "Пример: «майнинговый ЦОД на 300 ASIC в холодном регионе».",
    )
    await state.set_state(KPForm.dc_description)


@router.message(KPForm.dc_description)
async def process_dc_description(message: Message, state: FSMContext):
    await state.update_data(dc_description=message.text.strip())
    await message.answer(
        "Шаг 3/6: Какое оборудование используется?\n"
        "Пример: «ASIC Bitmain S19, 300 шт.»",
    )
    await state.set_state(KPForm.equipment_info)


@router.message(KPForm.equipment_info)
async def process_equipment_info(message: Message, state: FSMContext):
    await state.update_data(equipment_info=message.text.strip())
    await message.answer(
        "Шаг 4/6: Укажите регион и тариф на электроэнергию.\n"
        "Пример: «Красноярский край, 4.5 руб/кВт·ч».",
    )
    await state.set_state(KPForm.region_and_tariff)


@router.message(KPForm.region_and_tariff)
async def process_region_tariff(message: Message, state: FSMContext):
    await state.update_data(region_and_tariff=message.text.strip())
    await message.answer(
        "Шаг 5/6: Текущие затраты на электроэнергию в месяц (в рублях).\n"
        "Пример: 1200000",
    )
    await state.set_state(KPForm.current_monthly_cost)


@router.message(KPForm.current_monthly_cost)
async def process_cost(message: Message, state: FSMContext):
    text = message.text.replace(" ", "")
    if not text.isdigit():
        await message.answer("Пожалуйста, введите число, например: 1200000")
        return

    cost = int(text)
    await state.update_data(current_monthly_cost=cost)

    kb = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Экономия"),
                KeyboardButton(text="Надёжность"),
                KeyboardButton(text="Масштабирование"),
            ]
        ],
        resize_keyboard=True,
    )

    await message.answer(
        "Шаг 6/6: Что для клиента важнее всего?",
        reply_markup=kb,
    )
    await state.set_state(KPForm.client_focus)


@router.message(KPForm.client_focus)
async def process_focus(message: Message, state: FSMContext):
    focus = message.text.strip()
    await state.update_data(client_focus=focus)

    data = await state.get_data()

    summary = (
        f"Проверьте, всё ли верно:\n\n"
        f"Компания: {data['company_name']}\n"
        f"ЦОД: {data['dc_description']}\n"
        f"Оборудование: {data['equipment_info']}\n"
        f"Регион/тариф: {data['region_and_tariff']}\n"
        f"Затраты/мес: {data['current_monthly_cost']}\n"
        f"Приоритет: {data['client_focus']}\n\n"
        "Сгенерировать КП?"
    )

    kb = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="✅ Да, сгенерировать"),
                KeyboardButton(text="🔄 Заполнить заново"),
            ],
        ],
        resize_keyboard=True,
    )

    await message.answer(summary, reply_markup=kb)
    await state.set_state(KPForm.confirm)


@router.message(KPForm.confirm)
async def process_confirm(message: Message, state: FSMContext):
    text = message.text.strip()
    if text.startswith("🔄"):
        await state.clear()
        await message.answer(
            "Окей, давай начнём заново. Введите название компании клиента:",
            reply_markup=ReplyKeyboardRemove(),
        )
        await state.set_state(KPForm.company_name)
        return

    if not text.startswith("✅"):
        await message.answer("Пожалуйста, выберите один из вариантов: ✅ или 🔄.")
        return

    data = await state.get_data()

    calc = calculate_economics(
        current_monthly_cost=data["current_monthly_cost"],
        equipment_info=data["equipment_info"],
    )

    payload = {
        "company_name": data["company_name"],
        "dc_description": data["dc_description"],
        "equipment_info": data["equipment_info"],
        "region_and_tariff": data["region_and_tariff"],
        "current_monthly_cost": data["current_monthly_cost"],
        "client_focus": data["client_focus"],
        "estimated_savings_per_month": calc.estimated_savings_per_month,
        "estimated_roi_months": calc.estimated_roi_months,
    }

    await message.answer(
        "Формирую коммерческое предложение, это займет несколько секунд..."
    )

    proposal_text = generate_proposal(payload)

    await message.answer(
        "Готово! Вот сгенерированное коммерческое предложение:\n\n" + proposal_text,
        reply_markup=ReplyKeyboardRemove(),
    )

    await state.clear()
