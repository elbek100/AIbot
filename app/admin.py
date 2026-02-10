from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command, CommandStart, Filter

from app.states import Letters
from app.database.request import get_users

admin = Router()


class Admin(Filter):
    async def __call__(self, message: Message):
        return message.from_user.id in [1287978630, 123456789]


@admin.message(Admin(), Command('new_letters'))
async def new_letters(message: Message, state: FSMContext):
    await message.answer('Userlar uchun qanday yangiligingiz bor !')
    await state.set_state(Letters.message)


@admin.message(Letters.message)
async def new_letters_send(message: Message, state: FSMContext):
    await message.answer('Yuborish boshlandi !')
    users = await get_users()
    for user in users:
        try:
            await message.send_copy(chat_id=user.tg_id)
        except Exception as e:
            print(e)
    await message.answer('Habar hamma userlarga yetib bordi !')
    await state.clear()
