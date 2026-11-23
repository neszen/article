"""Business logic: save articles and search them.

Right now search is plain KEYWORD search with SQL ILIKE.
It only finds an article if the exact text you type appears in it.
"""
from typing import List, Optional

from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.models import Article
from app.schemas import ArticleCreate


def create_article(db: Session, data: ArticleCreate) -> Article:
    article = Article(
        title=data.title,
        content=data.content,
        category=data.category,
        author=data.author,
    )
    db.add(article)
    db.commit()
    db.refresh(article)
    return article


def list_articles(db: Session) -> List[Article]:
    return list(db.scalars(select(Article).order_by(Article.id)))


def get_article(db: Session, article_id: int) -> Optional[Article]:
    return db.get(Article, article_id)


def keyword_search(db: Session, query: str, limit: int = 10) -> List[Article]:
    # SQL generated:
    #   SELECT * FROM articles
    #   WHERE title ILIKE '%query%' OR content ILIKE '%query%'
    # ILIKE = case-insensitive LIKE. '%' = "anything before/after".
    pattern = f"%{query}%"
    stmt = (
        select(Article)
        .where(or_(Article.title.ilike(pattern), Article.content.ilike(pattern)))
        .order_by(Article.id)
        .limit(limit)
    )
    return list(db.scalars(stmt))

