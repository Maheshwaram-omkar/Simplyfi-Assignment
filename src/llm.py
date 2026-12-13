from __future__ import annotations

import os

from groq import Groq

FALLBACK_ANSWER = "I could not find this information in the provided dataset."


def generate_answer(question: str, sources: list[dict[str, object]]) -> str:
    """Use Groq with retrieved records only; use the record answer when no key exists."""
    if not sources:
        return FALLBACK_ANSWER

    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        # A useful, fully grounded local mode for setup and demos without credentials.
        return " ".join(dict.fromkeys(str(source["answer"]).strip() for source in sources))

    context = "\n\n".join(
        f"[{source['id']}] Question: {source['question']}\nAnswer: {source['answer']}"
        for source in sources
    )
    try:
        response = Groq(api_key=api_key).chat.completions.create(
            model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
            temperature=0,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Answer using only the supplied retrieved FAQ context. Do not use "
                        "general knowledge, assume, or invent facts. If the context does not "
                        f"contain the answer, reply exactly: {FALLBACK_ANSWER}"
                    ),
                },
                {
                    "role": "user",
                    "content": f"Retrieved context:\n{context}\n\nQuestion: {question}",
                },
            ],
        )
        answer = (response.choices[0].message.content or "").strip()
        if not answer:
            raise RuntimeError("The LLM returned an empty answer.")
        return answer
    except Exception as exc:
        raise RuntimeError(f"Groq request failed: {exc}") from exc
