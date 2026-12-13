from __future__ import annotations

import os
import re

from src.embeddings import encode_texts
from src.vector_store import FaissVectorStore


class Retriever:
    def __init__(self, model, documents: list[dict[str, object]]):
        self.model = model
        self.documents = documents
        self.store = FaissVectorStore(
            encode_texts(model, [str(doc["text"]) for doc in documents])
        )
        self.top_k = int(os.getenv("TOP_K", "3"))
        self.threshold = float(os.getenv("SIMILARITY_THRESHOLD", "0.30"))

    def retrieve(self, question: str) -> list[dict[str, object]]:
        vector = encode_texts(self.model, [question])[0]
        indices, scores = self.store.search(vector, self.top_k)
        results = []
        for index, score in zip(indices, scores):
            if index < 0 or float(score) < self.threshold:
                continue
            result = dict(self.documents[index])
            result["score"] = float(score)
            results.append(result)

        # A nearby FAQ can match the main topic while omitting an important
        # qualifier. Do not turn a generic fee/policy into an unsupported
        # claim about international, foreign, or overseas students.
        if re.search(r"\b(international|foreign|overseas)\b", question, re.I):
            retrieved_text = " ".join(str(item["text"]) for item in results)
            if not re.search(r"\b(international|foreign|overseas)\b", retrieved_text, re.I):
                return []
        return results
