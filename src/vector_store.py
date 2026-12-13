from __future__ import annotations

import faiss
import numpy as np


class FaissVectorStore:
    """In-memory FAISS inner-product index over normalized embeddings."""

    def __init__(self, embeddings: np.ndarray):
        vectors = np.asarray(embeddings, dtype="float32")
        if vectors.ndim != 2 or vectors.shape[0] == 0:
            raise ValueError("At least one two-dimensional embedding is required.")
        faiss.normalize_L2(vectors)
        self.index = faiss.IndexFlatIP(vectors.shape[1])
        self.index.add(vectors)

    def search(self, query_embedding: np.ndarray, top_k: int) -> tuple[list[int], list[float]]:
        query = np.asarray(query_embedding, dtype="float32").reshape(1, -1)
        faiss.normalize_L2(query)
        scores, indices = self.index.search(query, min(max(1, top_k), self.index.ntotal))
        return indices[0].tolist(), scores[0].tolist()
