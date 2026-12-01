# 📚 StudyMate — AI Study Assistant (RAG Chatbot)

**Course:** Selected Topics in AI 1 (AIE417) — Assignment 2

> StudyMate is an AI-powered study assistant that uses Retrieval-Augmented Generation to search
> educational documents and provide students with accurate, context-based answers.

## 1. Idea
**Problem:** students waste time searching lecture notes, PDFs and textbooks for answers.
**Solution:** a chatbot that answers from a knowledge base of AI/ML study material instead of
relying only on the LLM's general knowledge, and shows the sources it used.
**Target users:** university students learning AI, machine learning and deep learning.

## 2. Knowledge base (31 documents, ~131k words)
Stored in `data/documents/` (plain text); `data/sources.csv` lists title, publisher and source URL.
| Group | Documents |
|---|---|
| scikit-learn (16) | getting started, intro tutorial (supervised vs unsupervised), estimator setting, supervised tutorial, unsupervised tutorial, linear models, SVM, decision trees, neural networks, ensembles, nearest neighbors, clustering, PCA/decomposition, preprocessing, cross-validation, model evaluation |
| Keras (3) | Sequential model, Functional API, transfer learning |
| TensorFlow (6) | quickstart, classification, regression, overfit/underfit, image classification, CNN |
| Hugging Face (3) | NLP & LLMs, what Transformers can do, how Transformers work |
| Google DeepMind (3) | language models, generative models, reinforcement learning |

`python src/fetch_documents.py` re-downloads and cleans them from the official GitHub repositories.

## 3. Implementation (`src/rag.py`)
```
documents -> chunking -> Gemini embeddings -> NumPy cosine similarity -> Top-5 -> prompt -> Gemini answer
```
1. **Chunking (custom Python):** paragraph-aware sliding window, ~200 words per chunk with 40 words
   of overlap, so ideas that cross a boundary stay retrievable (818 chunks).
2. **Embeddings:** Gemini Embedding API (`gemini-embedding-001`, 768 dims). Chunks use task type
   `RETRIEVAL_DOCUMENT`, queries use `RETRIEVAL_QUERY`. Saved to `data/index/` once.
3. **Similarity (NumPy):** `cos(q,d) = q·d / (|q||d|)` computed for all chunks with one matrix product.
4. **Retrieval:** `np.argsort` on the scores, keep the Top-5 chunks.
5. **Generation:** a prompt with the 5 chunks as numbered context; Gemini (`gemini-2.5-flash`) must
   answer only from them, cite `[1]..[5]`, and say it can't find the answer if the context lacks it.
6. **UI:** Streamlit chat (`app.py`) with expandable source chunks + similarity scores, a Top-K slider,
   and a toggle that shows the plain-Gemini (no RAG) answer side by side.

## 4. Run it
```bash
pip install -r requirements.txt
export GOOGLE_API_KEY="your-key"      # Windows: set GOOGLE_API_KEY=your-key   (or put it in a .env file)
python src/build_index.py             # chunk + embed (~1 min, once)
streamlit run app.py                  # chatbot
python evaluation/run_eval.py         # evaluation
```
Model names can be changed with env vars `EMBED_MODEL` and `GEN_MODEL`.

## 5. Evaluation
`evaluation/questions.json` holds 12 questions (11 in scope, 1 out of scope to test hallucination).
`run_eval.py` answers each with and without RAG, and a Gemini judge scores relevance and correctness
(1–5) against a reference answer; it also reports key-point coverage. Full answers: `evaluation/EVALUATION.md`.

**Results:** _paste the averages table from `evaluation/EVALUATION.md` here after running._

## 6. Files
```
app.py                    Streamlit UI
src/rag.py                chunking, embeddings, cosine similarity, Top-K, generation
src/build_index.py        builds the embedding index
src/fetch_documents.py    downloads/cleans the knowledge base
data/documents, sources.csv
evaluation/               questions.json, run_eval.py, results (after running)
```
