from aiogram import types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from .config import settings
from .db import add_score, get_top

async def cmd_start(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[[
            InlineKeyboardButton(
                text="▶️ Play Game",
                web_app=WebAppInfo(url=settings.GAME_URL)
            )
        ]]
    )
    await message.answer("Welcome! Tap to start the game:", reply_markup=keyboard)

async def cmd_help(message: types.Message):
    await message.answer(
        "/start – Show start button\n"
        "/play – Launch the game\n"
        "/leaderboard – Show top players\n"
        "/submit <score> – Submit score"
    )

async def cmd_play(message: types.Message):
    await cmd_start(message)

async def cmd_submit(message: types.Message):
    parts = message.text.split()
    if len(parts) != 2:
        await message.reply("Usage: /submit <score>")
        return

    try:
        score = int(parts[1])
    except ValueError:
        await message.reply("Score must be a number.")
        return

    user = message.from_user
    await add_score(user.id, user.username, score)
    await message.reply(f"Score {score} saved!")

async def cmd_leaderboard(message: types.Message):
    top = await get_top()

    if not top:
        await message.reply("No scores yet.")
        return

    text = "🏆 Top Players:\n"
    rank = 1

    for user_id, username, score in top:
        name = username or str(user_id)
        text += f"{rank}. {name} — {score}\n"
        rank += 1

    await message.reply(text)
