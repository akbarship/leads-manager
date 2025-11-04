from aiogram import types, Router
from aiogram.filters import Command


router = Router()


@router.message(Command("start"))
async def start_command(message: types.Message):
    await message.answer("👋 Salom! Bu Aiogram 3 crash course misoli!")