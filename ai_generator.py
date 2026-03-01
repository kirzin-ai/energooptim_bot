from pathlib import Path
from openai import OpenAI

client = OpenAI()

BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_PATH = BASE_DIR / "knowledge" / "energooptim.md"
ENERGOOPTIM_KNOWLEDGE = KNOWLEDGE_PATH.read_text(encoding="utf-8")

SYSTEM_PROMPT = f"""
Ты — опытный менеджер по продажам компании, которая внедряет решение «ЭнергоОптим»
для оптимизации энергопотребления в майнинговых ЦОД.

Вот база знаний о продукте:
\"\"\"{ENERGOOPTIM_KNOWLEDGE}\"\"\"

Пиши в деловом стиле, понятно для владельцев и руководителей ЦОД.
Структура коммерческого предложения:
1. Краткое введение и описание продукта.
2. Описание текущих проблем и вызовов клиента.
3. Предлагаемое решение и ключевые функции ЭнергоОптим.
4. Экономический эффект: ориентировочная экономия и срок окупаемости.
5. Этапы внедрения и формат сотрудничества.
6. Поддержка и сопровождение.
7. Призыв к следующему шагу.
"""


def build_user_prompt(data: dict) -> str:
    return f"""
Сгенерируй коммерческое предложение для клиента по продаже решения «ЭнергоОптим».

Данные о клиенте:
- Название компании: {data['company_name']}
- Характеристики ЦОД: {data['dc_description']}
- Тип и объём оборудования: {data['equipment_info']}
- Регион и тариф на электроэнергию: {data['region_and_tariff']}
- Текущие затраты на электроэнергию в месяц: {data['current_monthly_cost']}
- Предполагаемый приоритет для клиента: {data['client_focus']}.

Рассчитанные ориентировочные показатели:
- Оценочная экономия на электроэнергии: {data['estimated_savings_per_month']} в месяц.
- Оценочный срок окупаемости проекта: {data['estimated_roi_months']} месяцев.

Учитывай, что это оценочные цифры, не давай юридически обязывающих обещаний.
Представь расчёты как ориентировочные сценарии.
Оформи коммерческое предложение в виде связного текста с подзаголовками.
"""


def generate_proposal(data: dict) -> str:
    user_prompt = build_user_prompt(data)

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
    )

    return response.output_text
