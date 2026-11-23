"""Data model: the 'articles' table in Postgres."""
from datetime import datetime

from sqlalchemy import DateTime, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class Article(Base):
    __tablename__ = "articles"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    content: Mapped[str] = mapped_column(Text)
    category: Mapped[str] = mapped_column(String(50), default="General")
    author: Mapped[str] = mapped_column(String(100), default="Guest Writer")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
