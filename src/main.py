import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiohttp import web
from .config import settings
from . import handlers, db

logging.basicConfig(level=logging.INFO)
bot = Bot(token=settings.BOT_TOKEN)
dp = Dispatcher()

# Register commands
@dp.message(Command("start"))
async def _(m): await handlers.cmd_start(m)

@dp.message(Command("help"))
async def _(m): await handlers.cmd_help(m)

@dp.message(Command("play"))
async def _(m): await handlers.cmd_play(m)

@dp.message(Command("submit"))
async def _(m): await handlers.cmd_submit(m)

@dp.message(Command("leaderboard"))
async def _(m): await handlers.cmd_leaderboard(m)

# Railway health check
async def health(request):
    return web.Response(text="OK")

async def start_health_server():
    app = web.Application()
    app.router.add_get("/", health)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", settings.PORT)
    await site.start()

async def main():
    await db.init_db()
    await start_health_server()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
