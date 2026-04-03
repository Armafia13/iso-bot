import re
import hashlib

from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from keyboards.buttons import after_profile_keyboard
from database import add_profile_request

router = Router()


class ProfileForm(StatesGroup):
    waiting_for_birth_date = State()


ARCHETYPES = {
    1:  ("Лидер",      "Ты рождён двигаться первым. Твоя сила — в инициативе и независимости. Основной вызов — не дать амбициям перекрыть связь с другими."),
    2:  ("Дипломат",   "Ты чувствуешь людей глубже чем большинство. Твоя сила — в умении объединять. Вызов — не растворяться в чужих желаниях."),
    3:  ("Творец",     "У тебя редкий дар — превращать идеи в образы, слова, смыслы. Твоя сила — в выражении. Вызов — не разбрасываться."),
    4:  ("Строитель",  "Ты создаёшь то что стоит долго. Твоя сила — в структуре и надёжности. Вызов — учиться отпускать контроль."),
    5:  ("Искатель",   "Ты живёшь через опыт и движение. Твоя сила — в адаптации и свободе. Вызов — научиться глубине, а не только ширине."),
    6:  ("Хранитель",  "Ты несёшь ответственность за тех кто рядом. Твоя сила — в заботе и красоте. Вызов — сначала наполнить себя."),
    7:  ("Мыслитель",  "Ты идёшь вглубь там где другие скользят по поверхности. Твоя сила — в анализе и интуиции. Вызов — доверять жизни."),
    8:  ("Созидатель", "Ты умеешь работать с ресурсами — энергией, деньгами, влиянием. Твоя сила — в реализации. Вызов — не путать власть с контролем."),
    9:  ("Мудрец",     "Ты пришёл с большим опытом — и несёшь его в мир. Твоя сила — в глубине и широте взгляда. Вызов — принять что не всех можно спасти."),
    11: ("Провидец",   "Тебе дан особый канал восприятия — интуиция сильнее логики. Твоя сила — в способности видеть невидимое. Вызов — заземлиться."),
    22: ("Мастер",     "Ты способен строить большое — не только для себя, но и для других. Твоя сила — в масштабе замысла. Вызов — не брать больше чем можешь нести."),
}

YEAR_MEANINGS = {
    1: "год новых начал — то что ты посеешь сейчас даст урожай в следующие 9 лет",
    2: "год партнёрств и терпения — важны отношения и детали",
    3: "год творчества и общения — твоя энергия хочет выражения",
    4: "год фундамента — время строить то что останется",
    5: "год перемен — жизнь сама толкает к новому",
    6: "год ответственности — фокус на доме, семье, близких",
    7: "год внутренней работы — время уйти вглубь",
    8: "год материализации — всё что строил начинает приносить плоды",
    9: "год завершений — что-то уходит чтобы освободить место",
}

GROWTH_POINTS = [
    "Обрати внимание на паттерны которые повторяются в отношениях — в них скрыт ключевой урок.",
    "Твой основной ресурс сейчас — качество внимания. Куда ты его направляешь — то и растёт.",
    "Между тем что ты делаешь и тем что чувствуешь есть разрыв. Работа с ним даст больше чем любая новая стратегия.",
    "Сейчас важнее замедлиться и понять — чем ускориться и действовать.",
    "Твои ограничения сейчас не внешние — они внутри. Именно там стоит начать.",
    "Есть что-то что ты давно знаешь но не делаешь. Разрыв между знанием и действием — это и есть точка роста.",
]


def reduce_to_single(n: int) -> int:
    while n > 9 and n not in (11, 22):
        n = sum(int(d) for d in str(n))
    return n


def generate_profile(birth_date: str) -> str:
    parts = birth_date.split(".")
    day, month = int(parts[0]), int(parts[1])

    life_path = reduce_to_single(sum(int(d) for d in birth_date.replace(".", "")))
    archetype_name, archetype_desc = ARCHETYPES.get(
        life_path, ("Исследователь", "Твой путь уникален — ищи свою систему координат.")
    )

    personal_year = reduce_to_single(sum(int(d) for d in f"{day}{month}2025"))
    year_meaning = YEAR_MEANINGS.get(personal_year, "время переосмыслить направление")

    growth_index = int(hashlib.md5(birth_date.encode()).hexdigest(), 16) % len(GROWTH_POINTS)
    growth_point = GROWTH_POINTS[growth_index]

    return (
        f"✦ Твой числовой профиль\n\n"
        f"Архетип: {archetype_name} (число {life_path})\n"
        f"{archetype_desc}\n\n"
        f"Энергия 2025 года — {personal_year}:\n"
        f"Это {year_meaning}.\n\n"
        f"Ключевая точка роста прямо сейчас:\n"
        f"{growth_point}\n\n"
        f"——\n\n"
        f"Это базовый срез твоей карты.\n"
        f"В полной Матрице Судьбы — ещё 12 разделов: кармические уроки, путь к деньгам, "
        f"модель в отношениях, личная практика под твой тип."
    )


@router.callback_query(F.data == "start_profile")
async def start_profile(callback: CallbackQuery, state: FSMContext):
    await state.set_state(ProfileForm.waiting_for_birth_date)
    await callback.message.edit_text(
        "Хорошо. Напиши свою дату рождения в формате ДД.ММ.ГГГГ\n\n"
        "Пример: 14.03.1991"
    )
    await callback.answer()


@router.message(ProfileForm.waiting_for_birth_date)
async def process_profile_date(message: Message, state: FSMContext):
    birth_date = message.text.strip()

    if not re.match(r"^\d{2}\.\d{2}\.\d{4}$", birth_date):
        await message.answer(
            "Напиши дату в формате ДД.ММ.ГГГГ\n"
            "Пример: 14.03.1991"
        )
        return

    await state.clear()
    await add_profile_request(message.from_user.id, birth_date)

    profile_text = generate_profile(birth_date)
    await message.answer(profile_text, reply_markup=after_profile_keyboard())
