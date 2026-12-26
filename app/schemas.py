from pydantic import BaseModel


class URLCreate(BaseModel):
    url: str

class URLResponse(BaseModel):
    code: str
    original_url: str