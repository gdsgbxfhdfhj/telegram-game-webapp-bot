# Telegram Game WebApp Bot

A production-ready Telegram bot that launches a GameMonetize web game inside Telegram using the WebApp button.

## Features
- Aiogram 3 professional structure
- WebApp button that opens your GameMonetize game
- Leaderboard (SQLite or PostgreSQL via Railway)
- Health endpoint for Railway deployment
- Fully Dockerized for one-click deployment

## Environment Variables
- BOT_TOKEN (required)
- GAME_URL (optional — default set in code)
- DATABASE_URL (optional — default SQLite)
- PORT (used by Railway automatically)

## How to Run (Local)

