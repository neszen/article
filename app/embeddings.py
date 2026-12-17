"""Embedding service: turns text into a vector (a list of numbers).

This is the ONLY file that knows which AI model we use.
Swap it for OpenAI / Cohere and nothing else in the app has to change.
"""
from functools import lru_cache
from typing import List

from sentence_transformers import SentenceTransformer

from app.config import settings


@lru_cache(maxsize=1)
def get_model() -> SentenceTransformer:
    # Downloaded once (~90 MB), then loaded from disk and reused for every request.
    return SentenceTransformer(settings.embedding_model)


def embed(text: str) -> List[float]:
    # normalize_embeddings=True -> every vector has length 1,
    # so cosine similarity scores are clean and comparable.
    return get_model().encode(text, normalize_embeddings=True).tolist()
