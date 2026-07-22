import asyncio
from os import getenv
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message


from faststream.rabbit import RabbitBroker
load_dotenv()
TOKEN = getenv("BOT_TOKEN")

broker = RabbitBroker()
bot = Bot(token=TOKEN)
dp = Dispatcher()

@broker.subscriber("timings")
async def handle_orders(data:str):
    await bot.send_message(chat_id=1772282781,text=data)

async def main():
    async with broker:
        await broker.start()
        print("Брокер стартовал")
        await dp.start_polling(bot)
    print("Все закончилось")


# @dp.message()
# async def handle_msg(msg:Message):
#     await msg.answer(f"Ваш чат айди = {msg.chat.id}")


if __name__ == "__main__":
    asyncio.run(main())