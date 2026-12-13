from __future__ import annotations

from io import BytesIO
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from src.chatbot import FAQChatbot  # noqa: E402
from src.data_loader import load_dataset  # noqa: E402
from src.embeddings import load_embedding_model  # noqa: E402
from src.preprocessing import records_to_documents  # noqa: E402

ROOT = Path(__file__).parent
DEFAULT_DATASET = ROOT / "data" / "college_faq.csv"


@st.cache_resource(show_spinner="Loading the sentence embedding model and FAQ index…")
def get_chatbot(file_bytes: bytes, filename: str) -> FAQChatbot:
    frame = load_dataset(BytesIO(file_bytes) if filename.endswith(".csv") else _NamedBytes(file_bytes, filename))
    documents = records_to_documents(frame)
    return FAQChatbot(load_embedding_model(), documents)


class _NamedBytes(BytesIO):
    def __init__(self, data: bytes, name: str):
        super().__init__(data)
        self.name = name


st.set_page_config(page_title="College FAQ Assistant", page_icon="🎓", layout="centered")
st.title("🎓 College FAQ Assistant")
st.caption(
    "Ask about courses, admissions, fees, placements, or campus facilities. "
    "Answers are grounded in the selected FAQ dataset."
)

with st.sidebar:
    st.header("Dataset")
    uploaded_file = st.file_uploader("Use a CSV or JSON FAQ file", type=["csv", "json"])
    if uploaded_file:
        dataset_bytes = uploaded_file.getvalue()
        dataset_name = uploaded_file.name.lower()
        st.caption(f"Using `{uploaded_file.name}`")
    else:
        dataset_bytes = DEFAULT_DATASET.read_bytes()
        dataset_name = DEFAULT_DATASET.name.lower()
        st.caption("Using the bundled college FAQ dataset.")
    st.divider()
    st.caption("A Groq API key enables LLM phrasing. Without it, the app returns the source answer directly.")

try:
    chatbot = get_chatbot(dataset_bytes, dataset_name)
    st.success("FAQ dataset is ready.", icon="✅")
except Exception as exc:
    st.error(f"Could not load the chatbot: {exc}")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.button("Clear conversation", type="secondary"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and message.get("sources"):
            with st.expander("Retrieved FAQ records"):
                for source in message["sources"]:
                    st.markdown(
                        f"**#{source['id']} · {source['category']} · similarity "
                        f"{source['score']:.3f}**\n\n"
                        f"**Q:** {source['question']}\n\n**A:** {source['answer']}"
                    )

prompt = st.chat_input("Ask a question about the college")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching the FAQ…"):
            try:
                result = chatbot.ask(prompt)
                st.markdown(result["answer"])
                if result["sources"]:
                    with st.expander("Retrieved FAQ records", expanded=True):
                        for source in result["sources"]:
                            st.markdown(
                                f"**#{source['id']} · {source['category']} · similarity "
                                f"{source['score']:.3f}**\n\n"
                                f"**Q:** {source['question']}\n\n**A:** {source['answer']}"
                            )
                st.session_state.messages.append(
                    {"role": "assistant", "content": result["answer"], "sources": result["sources"]}
                )
            except Exception as exc:
                error_message = f"I couldn't complete that request: {exc}"
                st.error(error_message)
                st.session_state.messages.append(
                    {"role": "assistant", "content": error_message, "sources": []}
                )
