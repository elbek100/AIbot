from decimal import Decimal

from app.database.models import async_session
from app.database.models import User, AiModels
from sqlalchemy import select, update, delete, desc


def connection(func):
    async def inner(*args, **kwargs):
        async with async_session() as session:
            return await func(session, *args, **kwargs)
    return inner


@connection
async def set_user(session, tg_id):
    user = await session.scalar(select(User).where(User.tg_id == tg_id))

    if not user:
        session.add(User(tg_id=tg_id, balance='0'))
        await session.commit()


@connection
async def get_user(session, tg_id):
    return await session.scalar(select(User).where(User.tg_id == tg_id))


@connection
async def get_users(session):
    return await session.scalars(select(User))


@connection
async def calculate(session, tg_id, summ, model):
    user = await session.scalar(select(User).where(User.tg_id == tg_id))
    model = await session.scalar(select(AiModels).where(AiModels.name == model))
    new_price = Decimal(Decimal(user.balance) - Decimal(Decimal(model.price) * Decimal(summ)))
    await session.execute(update(User).where(User.id == user.id).values(balance=str(new_price)))
    await session.commit()