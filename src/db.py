from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import Column, Integer, BigInteger, String
from .config import settings

engine = create_async_engine(settings.DATABASE_URL, future=True, echo=False)
AsyncSessionLocal = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)
Base = declarative_base()

class LeaderboardEntry(Base):
    __tablename__ = "leaderboard"
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, index=True)
    username = Column(String)
    score = Column(Integer, default=0)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def add_score(user_id: int, username: str | None, score: int):
    async with AsyncSessionLocal() as session:
        existing = await session.execute(
            "SELECT id, score FROM leaderboard WHERE user_id=:uid", {"uid": user_id}
        )
        row = existing.first()

        if row:
            entry_id, current_score = row
            if score > current_score:
                await session.execute(
                    "UPDATE leaderboard SET score=:s, username=:u WHERE id=:id",
                    {"s": score, "u": username, "id": entry_id},
                )
                await session.commit()
        else:
            await session.execute(
                "INSERT INTO leaderboard (user_id, username, score) VALUES (:uid, :u, :s)",
                {"uid": user_id, "u": username, "s": score},
            )
            await session.commit()

async def get_top(limit: int = 10):
    async with AsyncSessionLocal() as session:
        rows = await session.execute(
            "SELECT user_id, username, score FROM leaderboard ORDER BY score DESC LIMIT :n",
            {"n": limit},
        )
        return rows.fetchall()
