from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command, CommandStart
from decimal import Decimal

from app.states import ChatMessage
import app.keyboards as kb
from app.database.request import set_user, get_user, calculate

user = Router()


@user.message(F.text == 'Bekor qilish')
@user.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await set_user(message.from_user.id)
    await message.answer('Hush kelibsiz, Kategoriyani tanglang !', reply_markup=kb.menu)
    await state.clear()


@user.message(F.text == 'Chat')
async def chatting(message: Message, state: FSMContext):
    user = await get_user(message.from_user.id)
    if Decimal(user.balance) > 0:
        await state.set_state(ChatMessage.text)
        await message.answer('Nimani bilishni xoxlaysan !!!')
    else:
        await message.answer("Balansingizda mablag' yetarlik emas !")


@user.message(ChatMessage.text)
async def chatting_start(message: Message, state: FSMContext):
    user = await get_user(message.from_user.id)
    if Decimal(user.balance) > 0:
        await state.set_state(ChatMessage.wait)
        # response qabul qilinadi openai dan
        response = 75
        await calculate(message.from_user.id, response, 'gpt-4o')
        await message.answer('Javob kemadi !', reply_markup=kb.cancel)
        await state.set_state(ChatMessage.text)
    else:
        await message.answer("Balansingizda mablag' yetarlik emas !")


@user.message(ChatMessage.wait)
async def chatting_overrate(message: Message):
    await message.answer('Hoy, biroz kut...')

