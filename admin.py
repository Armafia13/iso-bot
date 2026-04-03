from aiogram import Router, Bot
from aiogram.types import Message
from aiogram.filters import Command

from config import ADMIN_ID, RESIDENCE_INVITE
from database import get_stats, get_all_users

router = Router()


def is_admin(message: Message) -> bool:
    return message.from_user.id == ADMIN_ID


# ── /stats ────────────────────────────────────────────────────────────────────

@router.message(Command("stats"))
async def stats_handler(message: Message):
    if not is_admin(message):
        return
    users, total_orders, pending = await get_stats()
    await message.answer(
        f"📊 Статистика ИСО\n\n"
        f"Пользователей в боте: {users}\n"
        f"Заказов Матрицы (всего): {total_orders}\n"
        f"Ожидают PDF: {pending}"
    )


# ── /send_pdf ─────────────────────────────────────────────────────────────────
# Использование: прикрепи PDF и в подписи напиши /send_pdf USER_ID

@router.message(Command("send_pdf"))
async def send_pdf_handler(message: Message, bot: Bot):
    if not is_admin(message):
        return

    parts = message.text.split()
    if len(parts) < 2:
        await message.answer(
            "Как использовать:\n\n"
            "1. Прикрепи PDF файл\n"
            "2. В подписи напиши: /send_pdf USER_ID\n\n"
            "ID пользователя приходит в уведомлении о заказе."
        )
        return

    if not message.document:
        await message.answer(
            "Прикрепи PDF файл к сообщению.\n"
            "В подписи напиши: /send_pdf USER_ID"
        )
        return

    try:
        user_id = int(parts[1])
        await bot.send_document(
            user_id,
            message.document.file_id,
            caption=(
                "Получил. Берусь за твою карту.\n\n"
                "PDF-отчёт готов — вот он. 🔮\n\n"
                "Если появятся вопросы — просто напиши."
            ),
        )
        await message.answer(f"✅ PDF отправлен пользователю {user_id}")
    except Exception as e:
        await message.answer(f"Ошибка: {e}")


# ── /send_invite ──────────────────────────────────────────────────────────────

@router.message(Command("send_invite"))
async def send_invite_handler(message: Message, bot: Bot):
    if not is_admin(message):
        return

    parts = message.text.split()
    if len(parts) < 2:
        await message.answer("Использование: /send_invite USER_ID")
        return

    try:
        user_id = int(parts[1])
        await bot.send_message(
            user_id,
            f"Всё готово.\n\n"
            f"Вот твоя ссылка для входа в закрытый канал:\n{RESIDENCE_INVITE}\n\n"
            f"Внутри три факультета — Mind, Body, Energy. "
            f"Заходи и осматривайся. Начни с того что откликается прямо сейчас.\n\n"
            f"Увидимся там.",
        )
        await message.answer(f"✅ Ссылка отправлена пользователю {user_id}")
    except Exception as e:
        await message.answer(f"Ошибка: {e}")


# ── /broadcast ────────────────────────────────────────────────────────────────

@router.message(Command("broadcast"))
async def broadcast_handler(message: Message, bot: Bot):
    if not is_admin(message):
        return

    text = message.text.replace("/broadcast", "", 1).strip()
    if not text:
        await message.answer("Использование: /broadcast Текст сообщения")
        return

    users = await get_all_users()
    sent, failed = 0, 0

    for user_id in users:
        try:
            await bot.send_message(user_id, text)
            sent += 1
        except Exception:
            failed += 1

    await message.answer(f"✅ Рассылка завершена\nОтправлено: {sent}\nОшибок: {failed}")
