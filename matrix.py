import re

from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from config import ADMIN_ID, RESIDENCE_INVITE
from keyboards.buttons import back_to_menu
from database import add_matrix_order

router = Router()


class MatrixForm(StatesGroup):
    waiting_for_birth_date = State()
    waiting_for_name = State()


@router.callback_query(F.data == "paid_matrix")
async def paid_matrix_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state(MatrixForm.waiting_for_birth_date)
    await state.update_data(product="matrix")
    await callback.message.edit_text(
        "Отлично. Теперь мне нужна одна вещь.\n\n"
        "Напиши свою дату рождения в формате ДД.ММ.ГГГГ\n\n"
        "Пример: 14.03.1991"
    )
    await callback.answer()


@router.callback_query(F.data == "paid_allin")
async def paid_allin_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state(MatrixForm.waiting_for_birth_date)
    await state.update_data(product="allin")
    await callback.message.edit_text(
        "Отлично. Начнём с двух вещей одновременно.\n\n"
        f"Вот ссылка для входа в Резиденцию — заходи уже сейчас:\n{RESIDENCE_INVITE}\n\n"
        "И напиши свою дату рождения в формате ДД.ММ.ГГГГ — возьмусь за твою Матрицу.\n\n"
        "Пример: 14.03.1991"
    )
    await callback.answer()


@router.message(MatrixForm.waiting_for_birth_date)
async def process_birth_date(message: Message, state: FSMContext):
    birth_date = message.text.strip()

    if not re.match(r"^\d{2}\.\d{2}\.\d{4}$", birth_date):
        await message.answer(
            "Пожалуйста, напиши дату в формате ДД.ММ.ГГГГ\n"
            "Пример: 14.03.1991"
        )
        return

    await state.update_data(birth_date=birth_date)
    await state.set_state(MatrixForm.waiting_for_name)
    await message.answer(
        "Теперь напиши полное имя — так как тебя назвали при рождении.\n\n"
        "Пример: Александр"
    )


@router.message(MatrixForm.waiting_for_name)
async def process_name(message: Message, state: FSMContext, bot: Bot):
    full_name = message.text.strip()
    data = await state.get_data()
    birth_date = data.get("birth_date")
    product = data.get("product", "matrix")

    await state.clear()
    await add_matrix_order(message.from_user.id, birth_date, full_name, product)

    product_label = "Матрица Судьбы" if product == "matrix" else "Всё включено (Матрица)"
    await bot.send_message(
        ADMIN_ID,
        f"📋 Новый заказ — {product_label}\n\n"
        f"Пользователь: @{message.from_user.username} (ID: {message.from_user.id})\n"
        f"Дата рождения: {birth_date}\n"
        f"Имя: {full_name}\n\n"
        f"Чтобы отправить PDF прикрепи файл и напиши:\n"
        f"/send_pdf {message.from_user.id}",
    )

    await message.answer(
        "Получил. Берусь за твою карту.\n\n"
        "PDF-отчёт будет готов в течение 24 часов — пришлю сюда в этот чат.\n\n"
        "Если появятся вопросы пока ждёшь — просто напиши.",
        reply_markup=back_to_menu(),
    )
