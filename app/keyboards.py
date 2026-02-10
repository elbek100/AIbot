from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='Chat')]
    ],
    resize_keyboard=True,
    input_field_placeholder='Tanla'
)

cancel = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='Bekor qilish')]
    ],
    resize_keyboard=True
)