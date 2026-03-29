# core/database.py
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Veritabanı Yolu (SQLite)
DATABASE_URL = "sqlite+aiosqlite:///./strawberry.db"

# Motoru Başlat
engine = create_async_engine(DATABASE_URL, echo=True)

# Oturum Fabrikası
async_session = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

# ORM Taban Sınıfı
Base = declarative_base()

# Bağımlılık Enjeksiyonu
async def get_db():
    async with async_session() as session:
        yield session