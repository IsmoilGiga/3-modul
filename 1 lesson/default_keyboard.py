from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard():
    button = KeyboardButton(text="Kompaniya haqida")
    button2 = KeyboardButton(text="Bizning mentorlar")
    button3 = KeyboardButton(text="Kurslarimiz")
    button4 = KeyboardButton(text="Kontaktlar")
    button5 = KeyboardButton(text="🇺🇿/🇷🇺 Til")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button3],
            [button4, button5],
        ],
        resize_keyboard=True
    )
    return rkm


def course_keyboard():
    button = KeyboardButton(text="Python")
    button2 = KeyboardButton(text="Frontend")
    button3 = KeyboardButton(text="Robotexnika")
    button4 = KeyboardButton(text="Scratch")
    button5 = KeyboardButton(text="Back")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button3], [button4],
            [button5]
        ],
        resize_keyboard=True
    )
    return rkm


def main_keyboard_ru():
    button = KeyboardButton(text="О компании")
    button2 = KeyboardButton(text="Наши менторы")
    button3 = KeyboardButton(text="Наши курсы")
    button4 = KeyboardButton(text="Контакты")
    button5 = KeyboardButton(text="🇷🇺/🇺🇿 Язык")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button3],
            [button4, button5],
        ],
        resize_keyboard=True
    )
    return rkm


def course_keyboard_ru():
    button = KeyboardButton(text="Пайтон")
    button2 = KeyboardButton(text="Фронтенд")
    button3 = KeyboardButton(text="Робототехника")
    button4 = KeyboardButton(text="Скратч")
    button5 = KeyboardButton(text="Назад")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button3], [button4],
            [button5]
        ],
        resize_keyboard=True
    )
    return rkm