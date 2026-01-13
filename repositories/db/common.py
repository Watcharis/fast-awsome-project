# from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import Session
from sqlalchemy.orm import sessionmaker
from sqlalchemy import event,select, text
from .profiles import Profiles
from sqlalchemy.ext.asyncio import async_sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession, AsyncAttrs
import asyncio
from typing import List, AsyncGenerator


# import os
# engine = create_engine("sqlite+pysqlite:///:memory:", echo=True)

# engine = create_async_pool_from_url("mysql+asyncmy://user:longpass@127.0.0.1:3306/lotto?charset=utf8mb4")

    
engine = create_async_engine(
    "mysql+asyncmy://user:longpass@127.0.0.1:3306/lotto?charset=utf8mb3",
    pool_size=10,         # Pool หลัก 10
    max_overflow=10,      # สามารถเปิดเพิ่มได้อีก 10 (รวมสูงสุด 20)
    pool_pre_ping=True    # ตรวจสอบสถานะการเชื่อมต่อเสมอ
)
print("engine :", engine)

# สร้าง Sessionmaker สำหรับจัดการ Transaction
async_session = sessionmaker(
    engine,
    expire_on_commit=False,
    class_=AsyncSession
)

async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency ที่สร้าง Session ให้ทุก Request และปิด Session เมื่อเสร็จสิ้น
    """
    async with async_session() as session:

        # yield session
        # await session.close()
        try:
            yield session
        finally:
            await session.close()