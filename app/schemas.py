from datetime import datetime

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
)


class URLCreate(BaseModel):
    url: str
    expires_at: AwareDatetime | None = None


class URLResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    code: str
    original_url: str
    created_at: datetime
    expires_at: datetime | None