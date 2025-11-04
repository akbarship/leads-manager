from config import BOT_TOKEN

from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from .handlers import start


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


dp.include_router(start.router)

