from __future__ import annotations

from src.llm import FALLBACK_ANSWER, generate_answer
from src.retriever import Retriever


class FAQChatbot:
    def __init__(self, model, documents):
        self.retriever = Retriever(model, documents)

    def ask(self, question: str) -> dict[str, object]:
        question = question.strip()
        if not question:
            raise ValueError("Enter a question to get started.")
        sources = self.retriever.retrieve(question)
        if not sources:
            return {"answer": FALLBACK_ANSWER, "sources": []}
        return {"answer": generate_answer(question, sources), "sources": sources}
