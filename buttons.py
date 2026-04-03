from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def enter_button():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Войти →", callback_data="enter")],
    ])


def qualifier_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="Голова не выключается — тревога, мысли, стресс",
            callback_data="q_stress",
        )],
        [InlineKeyboardButton(
            text="Делаю всё правильно, а результата нет",
            callback_data="q_stuck",
        )],
        [InlineKeyboardButton(
            text="Хочу понять себя глубже",
            callback_data="q_self",
        )],
        [InlineKeyboardButton(
            text="Просто изучаю тему осознанности",
            callback_data="q_explore",
        )],
    ])


def main_menu_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🧠 Резиденция — 990 ₽/мес",       callback_data="product_residence")],
        [InlineKeyboardButton(text="🔮 Матрица Судьбы — 1 490 ₽",     callback_data="product_matrix")],
        [InlineKeyboardButton(text="✦ Всё включено — 1 990 ₽",        callback_data="product_allin")],
        [InlineKeyboardButton(text="👁 Консультация — 3 500 ₽",        callback_data="product_consult")],
        [InlineKeyboardButton(text="◎ Числовой профиль — бесплатно",  callback_data="product_profile")],
        [InlineKeyboardButton(text="→ О проекте",                      callback_data="about")],
    ])


def back_to_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="← Назад в меню", callback_data="menu")],
    ])


def residence_keyboard(link: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Подключиться →", url=link)],
        [InlineKeyboardButton(text="Я оплатил — жду доступ", callback_data="paid_residence")],
        [InlineKeyboardButton(text="← Назад", callback_data="menu")],
    ])


def matrix_keyboard(link: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Получить свою Матрицу →", url=link)],
        [InlineKeyboardButton(text="Я оплатил", callback_data="paid_matrix")],
        [InlineKeyboardButton(text="← Назад", callback_data="menu")],
    ])


def allin_keyboard(link: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Взять всё включено →", url=link)],
        [InlineKeyboardButton(text="Я оплатил", callback_data="paid_allin")],
        [InlineKeyboardButton(text="← Назад", callback_data="menu")],
    ])


def consult_keyboard(link: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Записаться →", url=link)],
        [InlineKeyboardButton(text="Я оплатил", callback_data="paid_consult")],
        [InlineKeyboardButton(text="← Назад", callback_data="menu")],
    ])


def profile_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Узнать свой профиль →", callback_data="start_profile")],
        [InlineKeyboardButton(text="← Назад", callback_data="menu")],
    ])


def after_profile_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Получить полную Матрицу →", callback_data="product_matrix")],
        [InlineKeyboardButton(text="← В меню", callback_data="menu")],
    ])
