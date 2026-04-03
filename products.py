from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery

from config import TRIBUTE_LINKS, ADMIN_ID
from keyboards.buttons import (
    residence_keyboard, matrix_keyboard, allin_keyboard,
    consult_keyboard, profile_keyboard, back_to_menu,
)

router = Router()

RESIDENCE_TEXT = (
    "Закрытый канал — это не архив материалов.\n"
    "Это живое пространство где каждую неделю выходит то что не появится в открытом доступе.\n\n"
    "Внутри три факультета:\n\n"
    "Mind — как работает твоё мышление, убеждения и подсознание. "
    "Почему повторяются одни и те же сценарии — и как это остановить.\n\n"
    "Body — нейробиология эмоций, нейрохимия состояний, дыхание, сон, энергия тела. "
    "Не ЗОЖ-советы — механика изнутри.\n\n"
    "Energy — квантовое мышление, медитация, трансерфинг, управление вниманием и реальностью. "
    "Только то что можно применить.\n\n"
    "990 ₽ в месяц. Отписаться можно в любой момент."
)

MATRIX_TEXT = (
    "У каждого человека есть паттерны — способы реагировать, выбирать, строить отношения и зарабатывать. "
    "Большинство из них заложены до того как ты начал осознанно жить.\n\n"
    "Матрица Судьбы — это персональный разбор твоей карты по дате рождения. "
    "Не гороскоп. Инструмент для того чтобы увидеть себя со стороны — чётко и без иллюзий.\n\n"
    "Что внутри отчёта:\n\n"
    "— Портрет личности и доминирующие черты\n"
    "— Предназначение и личная миссия\n"
    "— Кармические уроки — что повторяется и почему\n"
    "— Модель поведения в отношениях\n"
    "— Твой путь к деньгам — через что идёт твой поток\n"
    "— Энергетический профиль текущего года\n"
    "— Ключевые точки силы по возрастам\n"
    "— Личная аффирмация и практика под твой тип\n\n"
    "15–20 страниц. PDF. Готов в течение 24 часов после оплаты.\n\n"
    "1 490 ₽ — разовый платёж."
)

ALLIN_TEXT = (
    "Если ты понимаешь что хочешь и Матрицу, и доступ в Резиденцию — этот вариант для тебя.\n\n"
    "Персональный PDF-отчёт по твоей карте плюс месяц в закрытом канале со всеми тремя факультетами.\n\n"
    "По отдельности — 2 480 ₽.\n"
    "Вместе — 1 990 ₽."
)

CONSULT_TEXT = (
    "Иногда нужен не контент, а живой разговор.\n\n"
    "Ты описываешь свою ситуацию — я отвечаю лично. "
    "Голосовым, видео или текстом — как удобнее для конкретного запроса.\n\n"
    "Без скриптов и общих слов. Разбираем именно то с чем ты пришёл — "
    "с пониманием механики того что происходит.\n\n"
    "После оплаты я напишу тебе сам и мы начнём.\n\n"
    "3 500 ₽"
)

ABOUT_TEXT = (
    "ИСО появился в 2024 году на Бали — как попытка структурировать то что реально работает.\n\n"
    "Нейробиология, квантовое мышление, психология подсознания, медитация, НЛП. "
    "Не по отдельности — а как единая система понимания себя и реальности.\n\n"
    "Я Арман. Не гуру и не коуч с сертификатом. "
    "Человек который прошёл через серьёзный личный кризис, глубоко погрузился в эту тему — "
    "и увидел результаты которые сложно было объяснить иначе.\n\n"
    "Делюсь этим не сверху вниз. Как равный — с теми кто тоже ищет."
)

PROFILE_TEXT = (
    "Введи свою дату рождения — и я покажу твой базовый энергетический профиль.\n\n"
    "Что получишь: архетип личности, доминирующая энергия этого года, "
    "одна ключевая точка роста прямо сейчас.\n\n"
    "Это сжатая версия. В полной Матрице Судьбы — ещё 12 разделов, включая кармические уроки, "
    "путь к деньгам и личную практику под твой тип.\n\n"
    "Бесплатно. Готов за несколько секунд."
)


@router.callback_query(F.data == "product_residence")
async def residence_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        RESIDENCE_TEXT,
        reply_markup=residence_keyboard(TRIBUTE_LINKS["residence"]),
    )
    await callback.answer()


@router.callback_query(F.data == "product_matrix")
async def matrix_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        MATRIX_TEXT,
        reply_markup=matrix_keyboard(TRIBUTE_LINKS["matrix"]),
    )
    await callback.answer()


@router.callback_query(F.data == "product_allin")
async def allin_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        ALLIN_TEXT,
        reply_markup=allin_keyboard(TRIBUTE_LINKS["all_in"]),
    )
    await callback.answer()


@router.callback_query(F.data == "product_consult")
async def consult_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        CONSULT_TEXT,
        reply_markup=consult_keyboard(TRIBUTE_LINKS["consult"]),
    )
    await callback.answer()


@router.callback_query(F.data == "about")
async def about_handler(callback: CallbackQuery):
    await callback.message.edit_text(ABOUT_TEXT, reply_markup=back_to_menu())
    await callback.answer()


@router.callback_query(F.data == "product_profile")
async def profile_page_handler(callback: CallbackQuery):
    await callback.message.edit_text(PROFILE_TEXT, reply_markup=profile_keyboard())
    await callback.answer()


# ── Подтверждения оплаты ──────────────────────────────────────────────────────

@router.callback_query(F.data == "paid_residence")
async def paid_residence(callback: CallbackQuery, bot: Bot):
    user = callback.from_user
    await bot.send_message(
        ADMIN_ID,
        f"💳 Новая оплата — Резиденция\n\n"
        f"Пользователь: @{user.username} (ID: {user.id})\n"
        f"Имя: {user.first_name}\n\n"
        f"Проверь оплату в Tribute и отправь ссылку:\n"
        f"/send_invite {user.id}",
    )
    await callback.message.edit_text(
        "Спасибо! Арман проверит оплату и пришлёт ссылку для входа.\n\n"
        "Обычно это занимает несколько минут.",
        reply_markup=back_to_menu(),
    )
    await callback.answer()


@router.callback_query(F.data == "paid_consult")
async def paid_consult(callback: CallbackQuery, bot: Bot):
    user = callback.from_user
    await bot.send_message(
        ADMIN_ID,
        f"💳 Новая оплата — Консультация\n\n"
        f"Пользователь: @{user.username} (ID: {user.id})\n"
        f"Имя: {user.first_name}\n\n"
        f"Напиши ему первым — он ждёт.",
    )
    await callback.message.edit_text(
        "Принято. Арман напишет тебе сам — обычно в течение нескольких часов.\n\n"
        "Просто жди сообщения здесь, в Telegram.",
        reply_markup=back_to_menu(),
    )
    await callback.answer()
