from pydantic import BaseModel, Field

class CommonResponse(BaseModel):
    code: int | None=None
    status: str| None=None
    error_message: str | None=Field(default=None)
