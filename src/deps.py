from sqlalchemy.ext.asyncio import AsyncSession
from db.session import LocalSession


async def get_session():
    async with LocalSession() as session:
        yield session
