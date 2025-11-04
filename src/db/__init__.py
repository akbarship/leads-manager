from .base import Base
from .session import engine, LocalSession
from .models import Lead

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Database initialized")