# College FAQ RAG Chatbot

A Streamlit chat app that answers questions from `data/college_faq.csv` using a small retrieval-augmented generation (RAG) pipeline. The bundled FAQ is illustrative sample data, not information from a real college or an external public dataset; replace it with your selected dataset for a real submission. The app embeds each FAQ with Sentence Transformers, searches a FAISS index, and optionally uses Groq to phrase answers using only retrieved records. Retrieved sources and similarity scores are shown with each response.

## Requirements

- Python 3.10 or later
- A Groq API key for LLM-generated answers (optional; without one, the app returns the retrieved dataset answer directly)
- Internet access on first run to download the embedding model and, when used, reach Groq

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set `GROQ_API_KEY` to your key. Keep `.env` private; it is excluded by `.gitignore`. `GROQ_MODEL` can be changed to a model enabled for your Groq account.

## Run

```powershell
streamlit run app.py
```

The app loads the bundled CSV by default. You can also upload a CSV or JSON file with `question` and `answer` columns/fields. Each row becomes one searchable document. Empty and duplicate rows are discarded. The index is rebuilt from the selected data at startup.

## Sample questions

- What programs can I study?
- How do I apply for admission?
- Does the college have a hostel?
- What is the hostel fee for international students? (should return the required unavailable response)
- What is the weather today? (should return the required unavailable response)

If relevant records do not meet the similarity threshold, the app returns exactly: **I could not find this information in the provided dataset.** The LLM is only called after this relevance check and receives only the retrieved FAQ records and the question.

## Project layout

```text
app.py
src/
  data_loader.py
  preprocessing.py
  embeddings.py
  vector_store.py
  retriever.py
  llm.py
  chatbot.py
data/college_faq.csv
docs/test_report.md
requirements.txt
```

## Evaluation notes and screenshots

The assignment asks for a report of at least 10 questions and screenshots of the running UI. `docs/test_report.md` provides the dataset-specific test cases and a results table to fill after running the app; actual answers depend on the configured model and environment, so they are intentionally not reported as observed here. Capture the home screen, a factual answer, a paraphrased answer, and an unsupported question after launch, then save them under `docs/screenshots/`.
