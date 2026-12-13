from __future__ import annotations

import json
from pathlib import Path
from typing import IO

import pandas as pd


def load_dataset(source: str | Path | IO[bytes] | IO[str]) -> pd.DataFrame:
    """Load a CSV or JSON FAQ file, normalize its fields, and remove bad rows."""
    name = getattr(source, "name", str(source)).lower()
    if name.endswith(".json"):
        frame = pd.read_json(source) if not hasattr(source, "read") else _read_json_upload(source)
    else:
        frame = pd.read_csv(source)

    frame.columns = [str(column).strip().lower() for column in frame.columns]
    if not {"question", "answer"}.issubset(frame.columns):
        raise ValueError("The dataset must have 'question' and 'answer' columns.")

    if "category" not in frame.columns:
        frame["category"] = "General"
    for column in ("question", "answer", "category"):
        frame[column] = frame[column].fillna("").astype(str).str.strip()

    frame = frame[(frame["question"] != "") & (frame["answer"] != "")]
    frame = frame.drop_duplicates(subset=["question", "answer"], keep="first")
    if frame.empty:
        raise ValueError("No usable FAQ records were found in the dataset.")
    return frame.reset_index(drop=True)


def _read_json_upload(source: IO[bytes] | IO[str]) -> pd.DataFrame:
    content = source.read()
    if isinstance(content, bytes):
        content = content.decode("utf-8-sig")
    value = json.loads(content)
    if isinstance(value, dict):
        value = value.get("data", [value])
    if not isinstance(value, list):
        raise ValueError("JSON must contain a list of FAQ records (or a 'data' list).")
    return pd.DataFrame(value)
