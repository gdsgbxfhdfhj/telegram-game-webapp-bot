import os
from dataclasses import dataclass

@dataclass
class Settings:
    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
    GAME_URL: str = os.getenv(
        "GAME_URL",
        "https://uncached.gamemonetize.co/exfdtiqpclhki6mvuiq1f6628eln6383/"
    )
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./data.db")
    PORT: int = int(os.getenv("PORT", 8080))

settings = Settings()
