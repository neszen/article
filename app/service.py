"""Business logic: save articles and search them.

- keyword_search:  plain SQL ILIKE, finds only exact text.
- semantic_search: compares meaning using vectors (pgvector).
"""
from typing import List, Optional, Tuple

from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.embeddings import embed
from app.models import Article
from app.schemas import ArticleCreate


def create_article(db: Session, data: ArticleCreate) -> Article:
    # Turn the article's text into a vector and store it next to the text.
    vector = embed(f"{data.title}. {data.content}")
    article = Article(
        title=data.title,
        content=data.content,
        category=data.category,
        author=data.author,
        embedding=vector,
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


def semantic_search(
    db: Session, query: str, limit: int = 5, min_score: float = 0.3
) -> List[Tuple[Article, float]]:
    # 1. Turn the question into a vector with the SAME model.
    query_vector = embed(query)

    # 2. Find the closest article vectors.
    # SQL generated:
    #   SELECT *, 1 - (embedding <=> :query_vector) AS score
    #   FROM articles ORDER BY embedding <=> :query_vector LIMIT 5
    # <=> is pgvector's cosine DISTANCE (0 = same). similarity = 1 - distance.
    distance = Article.embedding.cosine_distance(query_vector)
    stmt = select(Article, (1 - distance).label("score")).order_by(distance).limit(limit)

    # 3. Drop weak matches so unrelated articles don't show up.
    return [(a, float(s)) for a, s in db.execute(stmt).all() if s >= min_score]


def related_articles(db: Session, article: Article, limit: int = 3) -> List[Tuple[Article, float]]:
    # Same idea as search, but the "question" is the article's own vector.
    distance = Article.embedding.cosine_distance(article.embedding)
    stmt = (
        select(Article, (1 - distance).label("score"))
        .where(Article.id != article.id)
        .order_by(distance)
        .limit(limit)
    )
    return [(a, float(s)) for a, s in db.execute(stmt).all()]
