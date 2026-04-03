import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN
from database import init_db
from handlers import start, products, matrix, profile, admin

logging.basicConfig(level=logging.INFO)


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())

    # Порядок важен: matrix и profile — раньше products,
    # чтобы FSM-состояния обрабатывались первыми
    dp.include_router(start.router)
    dp.include_router(matrix.router)
    dp.include_router(profile.router)
    dp.include_router(products.router)
    dp.include_router(admin.router)

    await init_db()
    print("✅ Бот запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
