from aiogram.types import (ReplyKeyboardMarkup, KeyboardButton,
                           InlineKeyboardButton, InlineKeyboardMarkup)
class Keyboards:
    def __init__(self):
        self.main = ReplyKeyboardMarkup(keyboard=[
            [KeyboardButton(text='Fact')],
        ],
            resize_keyboard=True,
            input_field_placeholder='Choose one')
        self.setting = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Translate", callback_data='Translate')]
        ])
        self.hide = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="Hide", callback_data='Hide')]
        ])

kb = Keyboards()