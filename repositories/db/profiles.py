# from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, DateTime, func
from datetime import datetime
# from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy import select
from models.profiles import ProfileModelDBs
from .mysql import DbAsyncSession

# class Base(DeclarativeBase):
#     pass
Base = declarative_base()

# CREATE TABLE IF NOT EXISTS lotto.profiles (
# 	id int NOT NULL AUTO_INCREMENT,
# 	uuid varchar(255) NOT NULL UNIQUE,
# 	firstname varchar(255) NOT NULL UNIQUE,
# 	lastname varchar(255) NOT NULL UNIQUE,
# 	email varchar(255) NOT NULL UNIQUE,
# 	phone varchar(255) NOT NULL UNIQUE,
# 	created_at datetime NULL,
# 	updated_at datetime NULL,
# 	PRIMARY KEY (id)
# )
# ENGINE=InnoDB
# DEFAULT CHARSET=utf8mb3
# COLLATE=utf8mb3_general_ci;


class Profiles(Base):
    __tablename__ = "profiles"
    __table_args__ = {'schema': 'lotto'}
    
    # Primary key and UUID
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    uuid: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    # User info
    firstname: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    lastname: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    phone: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    # Timestamps
    created_at: Mapped[datetime | None] = mapped_column(DateTime, server_default=func.now(), nullable=True)
    updated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    def __repr__(self) -> str:
        """String representation of Profiles model."""
        data = self.map_model().model_dump_json()
        return data
    
    def map_model(self) -> ProfileModelDBs:
        """Map ORM model to Pydantic model."""
        return ProfileModelDBs(
            id=self.id,
            uuid=self.uuid,
            firstname=self.firstname,
            lastname=self.lastname,
            email=self.email,
            phone=self.phone,
            created_at=self.created_at,
            updated_at=self.updated_at
        )
        
class ProfileRepository:
    def __init__(self, session: DbAsyncSession):
        self.db = session
        return
    
    async def get_all(self):
        stmt = select(Profiles)
        try:
            execute_query = await self.db.execute(stmt)
            result = execute_query.scalars().all()
            await self.db.commit()
            return result
        except Exception as e:
            raise e
        
    async def get_profile_specific_field(self):
        stmt = select(
            Profiles.id.label("id"),
            Profiles.firstname.label("firstname"),
            Profiles.email.label("email")
        )
        try:
            execute_query = await self.db.execute(stmt)
            # return rows as mappings (dict-like) for easier consumption
            result = execute_query.mappings().all()
            await self.db.commit()
            return result
        except Exception as e:
            raise e
    
    async def get_by_id(self, id: int):
        stmt = select(Profiles).where(Profiles.id == id)
        try:
            execute_query = await self.db.execute(stmt)
            result = execute_query.scalar()
            print("result :", result)
            await self.db.commit()
            return result
        except Exception as e:
            raise e