from pydantic import BaseModel, Field
from datetime import datetime

class OtpModelDBs(BaseModel):
    id: int
    uuid: str
    otp: str
    created_at: datetime | None = Field(default=None)
    updated_at: datetime | None = Field(default=None)