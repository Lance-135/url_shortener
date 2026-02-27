from uuid import UUID
from pydantic import BaseModel, Field, HttpUrl


class UrlRequest(BaseModel):
    url: HttpUrl


class UrlDataList(BaseModel):
    id: UUID
    alias_url: str
    actual_url: str

    class Config:
        from_attributes = True
