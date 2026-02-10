from aiogram.fsm.state import StatesGroup, State


class ChatMessage(StatesGroup):
    text = State()
    wait = State()


class Letters(StatesGroup):
    message = State()