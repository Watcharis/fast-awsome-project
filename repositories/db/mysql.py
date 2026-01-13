from fastapi import Depends
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker, create_async_pool_from_url
from typing import Annotated

# 1. กำหนดค่าการเชื่อมต่อฐานข้อมูล
# รูปแบบ URL สำหรับ asyncmy ใน SQLAlchemy คือ "mysql+asyncmy://"
DATABASE_URL = "mysql+asyncmy://user:longpass@127.0.0.1:3306/lotto?charset=utf8mb4"

# 2. สร้าง Engine และ Sessionmaker แบบ Async
engine = create_async_engine(
    DATABASE_URL, 
    echo=True,
    pool_size=10,         # Pool หลัก 10
    max_overflow=10,      # สามารถเปิดเพิ่มได้อีก 10 (รวมสูงสุด 20)
    pool_pre_ping=True,    # ตรวจสอบสถานะการเชื่อมต่อเสมอ
    pool_timeout=30   # รอการเชื่อมต่อได้นานสุด 30 วินาที
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)

async def get_db_session():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

DbAsyncSession = Annotated[AsyncSession, Depends(get_db_session)]