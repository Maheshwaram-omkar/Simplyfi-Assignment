from __future__ import annotations

import pandas as pd


def records_to_documents(frame: pd.DataFrame) -> list[dict[str, object]]:
    """Represent each short FAQ row as one document while retaining its source."""
    documents: list[dict[str, object]] = []
    for row_number, row in frame.iterrows():
        question = str(row["question"]).strip()
        answer = str(row["answer"]).strip()
        category = str(row.get("category", "General")).strip() or "General"
        documents.append(
            {
                "id": int(row_number) + 1,
                "question": question,
                "answer": answer,
                "category": category,
                "text": f"Category: {category}\nQuestion: {question}\nAnswer: {answer}",
            }
        )
    return documents
