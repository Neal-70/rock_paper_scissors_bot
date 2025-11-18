from random import choice
from lexicon.lexicon import LEXICON_RU


def choice_bot() -> str:
    return choice((LEXICON_RU["rock"], LEXICON_RU["scissors"], LEXICON_RU["paper"]))


def who_is_winner(choice_bot: str, choice_user: str) -> str:
    if choice_bot == choice_user:
        return LEXICON_RU["nobody"]

    # бот выбрал камень
    if choice_bot == LEXICON_RU["rock"]:
        bot_win = True if choice_user == LEXICON_RU["scissors"] else False

    # бот выбрал ножницы
    if choice_bot == LEXICON_RU["scissors"]:
        bot_win = True if choice_user == LEXICON_RU["paper"] else False

    # бот выбрал бумагу
    if choice_bot == LEXICON_RU["paper"]:
        bot_win = True if choice_user == LEXICON_RU["rock"] else False

    if bot_win:
        return LEXICON_RU["bot_win"]
    else:
        return LEXICON_RU["user_win"]
