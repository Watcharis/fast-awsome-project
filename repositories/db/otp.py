from sqlalchemy.orm import declarative_base, Mapped, mapped_column
from sqlalchemy import String, DateTime, func
from models.otp import OtpModelDBs
from datetime import datetime

Base = declarative_base()

class OtpUser(Base):
    __tablename__ = "otp_user"

    id = Mapped[int] = mapped_column(primary_key=True, autoincrement=True, index=True)
    uuid = Mapped[str] = mapped_column(String(255), nullable=False, unique=True, index=True)
    otp = Mapped[str] = mapped_column(String(255), nullable=False)
    # Timestamps
    created_at: Mapped[datetime | None] = mapped_column(DateTime, server_default=func.now(), nullable=True)
    updated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    
    def __repr__(self) -> str:
        """String representation of OtpUser model."""
        return self.map_model().model_dump_json()
    
    def map_model(self) -> OtpModelDBs:
        """Map ORM model to Pydantic model."""
        return OtpModelDBs(
            id=self.id,
            uuid=self.uuid,
            otp=self.otp,
            created_at=self.created_at,
            updated_at=self.updated_at
        )