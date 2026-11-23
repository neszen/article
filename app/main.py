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
from app.schemas import ArticleCreate, ArticleOut, SearchResponse

STATIC_DIR = Path(__file__).parent / "static"


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()  # create the table if it doesn't exist
    yield


app = FastAPI(title="Article Search API", version="1.0.0", lifespan=lifespan)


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


@app.get("/api/search", response_model=SearchResponse)
def search(
    q: str = Query(..., min_length=1, description="Search text"),
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db),
):
    results = service.keyword_search(db, q, limit)
    return SearchResponse(query=q, count=len(results), results=results)

