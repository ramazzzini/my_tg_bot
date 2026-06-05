from aiogram import Bot, Dispatcher
import asyncio
from handlers import router
from database import Database
from os import getenv
from dotenv import load_dotenv


load_dotenv()
TOKEN = getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()
db = Database()

dp.include_router(router)


async def main():
    try:
        print('Start...')
        await dp.start_polling(bot)
    finally:
        db.close()


if __name__ == '__main__':
    asyncio.run(main())
