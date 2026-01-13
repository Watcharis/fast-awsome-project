from pydantic import BaseModel, Field
from datetime import datetime, date

class ProfileModelDBs(BaseModel):
    id: int
    uuid: str
    firstname: str
    lastname: str
    email: str
    phone: str
    created_at: datetime | None = Field(default=None)
    updated_at: datetime | None = Field(default=None)