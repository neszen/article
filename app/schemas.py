"""API contracts (Pydantic): what goes in and comes out over HTTP."""
from datetime import datetime
from typing import List

from pydantic import BaseModel, ConfigDict, Field


class ArticleCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    content: str = Field(..., min_length=1)


class ArticleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    created_at: datetime


class SearchResponse(BaseModel):
    query: str
    count: int
    results: List[ArticleOut]
