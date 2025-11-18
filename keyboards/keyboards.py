from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from lexicon.lexicon import LEXICON_RU

kb_builder_start = ReplyKeyboardBuilder()
kb_builder_game = ReplyKeyboardBuilder()

btn_yes = KeyboardButton(text=LEXICON_RU["btn_yes"])
btn_no = KeyboardButton(text=LEXICON_RU["btn_no"])

btn_rock = KeyboardButton(text=LEXICON_RU["rock"])
btn_scissors = KeyboardButton(text=LEXICON_RU["scissors"])
btn_paper = KeyboardButton(text=LEXICON_RU["paper"])

kb_builder_start.row(btn_yes, btn_no)
kb_builder_game.row(btn_rock, btn_scissors, btn_paper)

kb_start = kb_builder_start.as_markup(resize_keyboard=True)
kb_game = kb_builder_game.as_markup(resize_keyboard=True)
