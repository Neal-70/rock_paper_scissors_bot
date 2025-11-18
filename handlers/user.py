from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command

from lexicon.lexicon import LEXICON_RU
from keyboards.keyboards import kb_start, kb_game
from services.services import choice_bot, who_is_winner

router = Router()


@router.message(CommandStart())
async def command_start(message: Message):
    await message.answer(text=LEXICON_RU["/start"], reply_markup=kb_start)


@router.message(Command(commands="help"))
async def command_help(message: Message):
    await message.answer(text=LEXICON_RU["/help"])


@router.message(F.text.lower().contains("не хочу"))
async def process_start(message: Message):
    await message.answer(text=LEXICON_RU["no"], reply_markup=kb_start)


@router.message(F.text.lower().contains("давай"))
async def process_start(message: Message):
    await message.answer(text=LEXICON_RU["yes"], reply_markup=kb_game)


@router.message(F.text.in_({LEXICON_RU["rock"], LEXICON_RU["scissors"], LEXICON_RU["paper"]}))
async def process_start(message: Message):
    bot_answer = choice_bot()
    user_choice = message.text
    await message.answer(text=LEXICON_RU["choice_bot"] + bot_answer, reply_markup=kb_game)
    answer_message = who_is_winner(bot_answer, user_choice)
    await message.answer(text=answer_message, reply_markup=kb_start)
