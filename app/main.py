"""HTTP API (FastAPI): routes + the search page."""
from contextlib import asynccontextmanager
from pathlib import Path
from typing import List

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from app import service
from app.db import get_db, init_db
from app.embeddings import get_model
from app.schemas import (
    ArticleCreate,
    ArticleOut,
    SearchResponse,
    SemanticResult,
    SemanticSearchResponse,
)

STATIC_DIR = Path(__file__).parent / "static"


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()  # create the table if it doesn't exist
    get_model()  # load the AI model once at startup, so the first search is fast
    yield


app = FastAPI(title="Semantic Search API", version="1.0.0", lifespan=lifespan)


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/articles/{article_id}", include_in_schema=False)
def article_page(article_id: int):
    return FileResponse(STATIC_DIR / "article.html")


@app.post("/api/articles", response_model=ArticleOut, status_code=201)
def create_article(payload: ArticleCreate, db: Session = Depends(get_db)):
    return service.create_article(db, payload)


@app.get("/api/articles", response_model=List[ArticleOut])
def list_articles(db: Session = Depends(get_db)):
    return service.list_articles(db)


@app.get("/api/articles/{article_id}", response_model=ArticleOut)
def read_article(article_id: int, db: Session = Depends(get_db)):
    article = service.get_article(db, article_id)
    if article is None:
        raise HTTPException(404, "Article not found")
    return article


@app.get("/api/articles/{article_id}/related", response_model=List[SemanticResult])
def related(article_id: int, limit: int = Query(3, ge=1, le=10), db: Session = Depends(get_db)):
    article = service.get_article(db, article_id)
    if article is None:
        raise HTTPException(404, "Article not found")
    return [
        SemanticResult(article=ArticleOut.model_validate(a), score=s)
        for a, s in service.related_articles(db, article, limit)
    ]


@app.get("/api/search", response_model=SearchResponse)
def search(
    q: str = Query(..., min_length=1, description="Search text"),
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db),
):
    results = service.keyword_search(db, q, limit)
    return SearchResponse(query=q, count=len(results), results=results)


@app.get("/api/search/semantic", response_model=SemanticSearchResponse)
def semantic_search(
    q: str = Query(..., min_length=1, description="Ask in your own words"),
    limit: int = Query(5, ge=1, le=50),
    min_score: float = Query(0.3, ge=0.0, le=1.0, description="Hide weaker matches"),
    db: Session = Depends(get_db),
):
    hits = service.semantic_search(db, q, limit, min_score)
    return SemanticSearchResponse(
        query=q,
        count=len(hits),
        results=[SemanticResult(article=ArticleOut.model_validate(a), score=s) for a, s in hits],
    )
