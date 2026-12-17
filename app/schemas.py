"""API contracts (Pydantic): what goes in and comes out over HTTP."""
from datetime import datetime
from typing import List

from pydantic import BaseModel, ConfigDict, Field


class ArticleCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    content: str = Field(..., min_length=1)
    category: str = Field("General", max_length=50)
    author: str = Field("Guest Writer", max_length=100)


class ArticleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    category: str
    author: str
    created_at: datetime


class SemanticResult(BaseModel):
    article: ArticleOut
    score: float = Field(..., description="Cosine similarity: 1.0 = same meaning, 0 = unrelated")


class SemanticSearchResponse(BaseModel):
    query: str
    count: int
    results: List[SemanticResult]


class SearchResponse(BaseModel):
    query: str
    count: int
    results: List[ArticleOut]
