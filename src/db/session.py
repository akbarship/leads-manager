from config import DATABASE_URL
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker



engine = create_async_engine(DATABASE_URL, echo=True)
LocalSession = async_sessionmaker(engine, expire_on_commit=False) 