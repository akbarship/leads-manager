import uvicorn
import asyncio


from fastapi import FastAPI, Request
from aiogram import types
from config import WEBHOOK_URL
from .bot import bot, dp
from .db import init_db

app = FastAPI()


@app.post("/webhook")
async def telegram_webhook(request: Request):
    data = await request.json()
    update = types.Update(**data)
    await dp.feed_update(bot, update)
    return {"status": "ok"}



@app.on_event("startup")
async def on_startup():
    await init_db()
    await bot.set_webhook(f"{WEBHOOK_URL}/webhook")
    print("Webhook set!")


if __name__ == "__main__":
    uvicorn.run("src.__main__:app", port=8080, reload=True)