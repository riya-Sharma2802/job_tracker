#this code is used to connect FastAPI with PostgreSQL asynchronously using SQLAlchemy 2.0. 

from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker
from app.core.config import settings

#the engine manages database connection
engine = create_async_engine(settings.database_url)


SessionLocal= async_sessionmaker(engine,expire_on_commit=False)
async def get_db():
  async with SessionLocal() as session:
    yield session
