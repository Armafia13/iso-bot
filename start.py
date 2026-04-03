from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart

from keyboards.buttons import enter_button, qualifier_keyboard, main_menu_keyboard
from database import add_user

router = Router()

WELCOME_TEXT = (
    "Большинство людей попадают сюда не случайно.\n\n"
    "Что-то привело тебя — ощущение что ты можешь больше, усталость от одних и тех же кругов, "
    "или просто интерес к тому как всё устроено на самом деле.\n\n"
    "ИСО — это не мотивация и не эзотерика. Это место где мы разбираем как работает мозг, "
    "реальность и человек. Без пафоса, с доказательствами, с практикой.\n\n"
    "Я Арман. Живу между Москвой и Бали. Прошёл через это сам — и теперь это моя работа."
)

QUALIFIER_TEXT = (
    "Прежде чем я покажу что здесь есть —\n"
    "скажи, что тебя сюда привело?"
)

MENU_TEXT = (
    "Это твоё пространство.\n"
    "Возвращайся когда нужно — всё здесь."
)


@router.message(CommandStart())
async def start_handler(message: Message):
    await add_user(
        message.from_user.id,
        message.from_user.username or "",
        message.from_user.first_name or "",
    )
    await message.answer(WELCOME_TEXT, reply_markup=enter_button())


@router.callback_query(F.data == "enter")
async def enter_handler(callback: CallbackQuery):
    await callback.message.edit_text(QUALIFIER_TEXT, reply_markup=qualifier_keyboard())
    await callback.answer()


@router.callback_query(F.data.startswith("q_"))
async def qualifier_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        f"Понял. Покажу что здесь есть — думаю, кое-что тебя зацепит.\n\n{MENU_TEXT}",
        reply_markup=main_menu_keyboard(),
    )
    await callback.answer()


@router.callback_query(F.data == "menu")
async def menu_handler(callback: CallbackQuery):
    await callback.message.edit_text(MENU_TEXT, reply_markup=main_menu_keyboard())
    await callback.answer()
