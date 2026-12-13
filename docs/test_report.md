# RAG chatbot test report

**Dataset:** `data/college_faq.csv` (illustrative college FAQ sample)<br>
**Test method:** Streamlit chatbot, Sentence Transformers embeddings, FAISS retrieval, and Groq when configured.<br>
**Report status:** Partially executed. The two user-observed responses below are recorded. Remaining cases could not be run in this workspace because the embedding model was not cached and Hugging Face access was blocked. No result is claimed for those cases.

| Test case | User question | Expected result from this dataset | Actual result | Status |
|---:|---|---|---|---|
| 1 | What courses are available? | List B.Tech in Computer Science, Information Technology, Electronics and Communication, and Mechanical Engineering, plus MBA and MCA. | Not run: embedding model unavailable in this workspace. | Not run |
| 2 | What is the admission process? | Describe submitting the online application and academic records, taking the applicable entrance/selection process, then completing document verification if selected. | Not run: embedding model unavailable in this workspace. | Not run |
| 3 | Does the college provide hostel facilities? | Yes. Separate student accommodation is available subject to room availability, with furnished rooms, dining, and basic security. | Not run: embedding model unavailable in this workspace. | Not run |
| 4 | Which programs can students study? | Return the listed programs: B.Tech branches, MBA, and MCA. | Not run: embedding model unavailable in this workspace. | Not run |
| 5 | What is the placement support? | Describe career guidance, resume support, interview preparation, internship information, and placement drives. | Not run: embedding model unavailable in this workspace. | Not run |
| 6 | What is the weather today? | `I could not find this information in the provided dataset.` | `I could not find this information in the provided dataset.` (observed in the user's app session) | Pass — fallback observed |
| 7 | What scholarships are available? | Merit-based scholarships may be available to eligible students; eligibility and amounts follow the college policy. This is present in the dataset, so it should not receive the fallback. | Not run: embedding model unavailable in this workspace. | Not run |
| 8 | Explain the admission procedure. | Summarize the online application, academic documents, applicable entrance/selection process, offer, and document verification. | Not run: embedding model unavailable in this workspace. | Not run |
| 9 | What is the hostel fee? | The dataset lists an indicative hostel and dining charge of INR 90,000 per academic year, subject to confirmation with the hostel office. | Not run: embedding model unavailable in this workspace. | Not run |
| 10 | What facilities does the college offer? | Mention the central library, computer and engineering labs, sports grounds, cafeteria, medical support, Wi-Fi, and student activity spaces. | Not run: embedding model unavailable in this workspace. | Not run |

## Additional observed grounding case

| User question | Expected result | Actual result | Status |
|---|---|---|---|
| What is the hostel fee for international students? | Fallback, because the dataset gives a general hostel charge but no international-student-specific fee. | `I could not find this information in the provided dataset.` (observed in the user's app session) | Pass — unsupported detail refused |

## Execution note

I attempted to execute the report cases locally in no-API-key mode. The run stopped before answering because loading `sentence-transformers/all-MiniLM-L6-v2` required a Hugging Face download, and network access was denied. The unrun cases should be completed in the environment where the model is available. Mark a factual case Pass only if its answer is supported by the displayed retrieved FAQ source; mark it Fail if the response invents details or uses the fallback despite relevant data.
