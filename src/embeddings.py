from __future__ import annotations

import os

from sentence_transformers import SentenceTransformer


def load_embedding_model() -> SentenceTransformer:
    model_name = os.getenv(
        "EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
    )
    return SentenceTransformer(model_name)


def encode_texts(model: SentenceTransformer, texts: list[str]):
    """Return normalized float32 embeddings for cosine similarity search."""
    return model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    )
