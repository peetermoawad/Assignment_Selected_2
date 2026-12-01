"""StudyMate core RAG pipeline.

Pipeline:  documents -> chunks -> Gemini embeddings -> (NumPy) cosine similarity
           -> Top-K chunks -> prompt -> Gemini answer.
Only `requests` and `numpy` are used; every step is written out explicitly.
"""
import json, os, re, time
from pathlib import Path
import numpy as np
import requests

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "data" / "documents"
INDEX_DIR = ROOT / "data" / "index"

API = "https://generativelanguage.googleapis.com/v1beta"
EMBED_MODEL = os.getenv("EMBED_MODEL", "gemini-embedding-001")
GEN_MODEL = os.getenv("GEN_MODEL", "gemini-3.5-flash-lite")
EMBED_DIM = 768            # gemini-embedding-001 supports reduced dims; 768 is plenty and smaller
CHUNK_WORDS, OVERLAP_WORDS = 200, 40
TOP_K = 5


def get_api_key(explicit=None):
    key = explicit or os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not key:
        env = ROOT / ".env"                      # simple .env support (KEY=value)
        if env.exists():
            for line in env.read_text().splitlines():
                if line.startswith(("GOOGLE_API_KEY=", "GEMINI_API_KEY=")):
                    key = line.split("=", 1)[1].strip().strip('"\'')
    if not key:
        raise RuntimeError("No Google API key. Set GOOGLE_API_KEY (env var or .env file).")
    return key


class QuotaExceeded(RuntimeError):
    """Daily/plan quota is used up - retrying will not help."""


def _post(url, payload, key, retries=6):
    """POST with exponential backoff (handles free-tier rate limits 429 / 5xx)."""
    for attempt in range(retries):
        r = requests.post(url, json=payload, headers={"x-goog-api-key": key}, timeout=120)
        if r.status_code == 200:
            return r.json()
        if r.status_code == 429 and ("PerDay" in r.text or "limit: 0" in r.text):
            raise QuotaExceeded(f"Daily quota exhausted for this model: {r.text[:300]}")
        if r.status_code in (429, 500, 503) and attempt < retries - 1:
            time.sleep(min(2 ** attempt * 2, 60)); continue
        raise RuntimeError(f"Gemini API error {r.status_code}: {r.text[:400]}")


# ---------------------------------------------------------------- 1. documents
def load_documents(docs_dir=DOCS_DIR):
    """Return [{'doc': filename, 'title': ..., 'text': ...}] for every .txt file."""
    docs = []
    for p in sorted(Path(docs_dir).glob("*.txt")):
        text = p.read_text(encoding="utf-8")
        docs.append({"doc": p.name, "title": text.split("\n", 1)[0].strip(), "text": text})
    return docs


# ------------------------------------------------------------------ 2. chunking
def chunk_text(text, chunk_words=CHUNK_WORDS, overlap=OVERLAP_WORDS):
    """Custom paragraph-aware sliding-window chunker.

    Paragraphs are never split mid-way unless a single paragraph is longer than
    `chunk_words`. Consecutive chunks share ~`overlap` words so an idea that
    straddles a boundary is still retrievable.
    """
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    units = []                                   # split over-long paragraphs by words
    for p in paras:
        w = p.split()
        if len(w) <= chunk_words:
            units.append(p)
        else:
            step = chunk_words - overlap
            units += [" ".join(w[i:i + chunk_words]) for i in range(0, len(w), step)]
    chunks, cur, cur_len = [], [], 0
    for u in units:
        n = len(u.split())
        if cur and cur_len + n > chunk_words:
            chunks.append("\n\n".join(cur))
            tail, keep = [], 0                   # carry the last paragraphs as overlap
            for prev in reversed(cur):
                keep += len(prev.split())
                if keep > overlap: break
                tail.insert(0, prev)
            cur, cur_len = tail, sum(len(t.split()) for t in tail)
        cur.append(u); cur_len += n
    if cur:
        chunks.append("\n\n".join(cur))
    return [c for c in chunks if len(c.split()) >= 15]   # drop tiny fragments


def build_chunks(docs):
    out = []
    for d in docs:
        for i, c in enumerate(chunk_text(d["text"])):
            out.append({"doc": d["doc"], "title": d["title"], "chunk_id": i, "text": c})
    return out


# ----------------------------------------------------------------- 3. embeddings
def embed_texts(texts, key, task_type, batch_size=50):
    """Embed texts with the Gemini Embedding API -> float32 array (n, EMBED_DIM)."""
    vecs = []
    for i in range(0, len(texts), batch_size):
        batch = texts[i:i + batch_size]
        payload = {"requests": [{
            "model": f"models/{EMBED_MODEL}",
            "content": {"parts": [{"text": t}]},
            "taskType": task_type,
            "outputDimensionality": EMBED_DIM,
        } for t in batch]}
        data = _post(f"{API}/models/{EMBED_MODEL}:batchEmbedContents", payload, key)
        vecs += [e["values"] for e in data["embeddings"]]
        print(f"  embedded {min(i + batch_size, len(texts))}/{len(texts)}", flush=True)
    return np.asarray(vecs, dtype=np.float32)


def build_index(key, docs_dir=DOCS_DIR, index_dir=INDEX_DIR):
    docs = load_documents(docs_dir)
    chunks = build_chunks(docs)
    print(f"{len(docs)} documents -> {len(chunks)} chunks")
    emb = embed_texts([f"{c['title']}\n{c['text']}" for c in chunks], key, "RETRIEVAL_DOCUMENT")
    index_dir.mkdir(parents=True, exist_ok=True)
    np.save(index_dir / "embeddings.npy", emb)
    (index_dir / "chunks.json").write_text(json.dumps(chunks, ensure_ascii=False), encoding="utf-8")
    return chunks, emb


def load_index(index_dir=INDEX_DIR):
    emb = np.load(index_dir / "embeddings.npy")
    chunks = json.loads((index_dir / "chunks.json").read_text(encoding="utf-8"))
    return chunks, emb


# ------------------------------------------- 4. cosine similarity + Top-K (NumPy)
def cosine_similarity(query_vec, matrix):
    """cos(q, d) = (q . d) / (|q| * |d|) for every row d of `matrix` (pure NumPy)."""
    q = np.asarray(query_vec, dtype=np.float32)
    dots = matrix @ q                                         # dot products
    norms = np.linalg.norm(matrix, axis=1) * np.linalg.norm(q)  # |d| * |q|
    return dots / np.maximum(norms, 1e-12)


def retrieve(query, chunks, emb, key, k=TOP_K):
    """Embed the query, score all chunks, return the Top-K [(score, chunk), ...]."""
    q = embed_texts([query], key, "RETRIEVAL_QUERY")[0]
    scores = cosine_similarity(q, emb)
    top = np.argsort(scores)[::-1][:k]                        # highest similarity first
    return [(float(scores[i]), chunks[i]) for i in top]


# --------------------------------------------------------------- 5. generation
def generate(prompt, key, model=GEN_MODEL, temperature=0.2):
    payload = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
               "generationConfig": {"temperature": temperature}}
    data = _post(f"{API}/models/{model}:generateContent", payload, key)
    try:
        return "".join(p.get("text", "") for p in data["candidates"][0]["content"]["parts"]).strip()
    except (KeyError, IndexError):
        return f"[No answer returned: {json.dumps(data)[:300]}]"


RAG_PROMPT = """You are StudyMate, a study assistant for AI and machine learning students.
Answer the student's question using ONLY the context below. Explain clearly and simply,
as a good tutor would. Cite the sources you used like [1], [2]. If the context does not
contain the answer, say "I couldn't find this in my study materials" instead of guessing.

CONTEXT:
{context}

QUESTION: {question}

ANSWER:"""

PLAIN_PROMPT = """You are a study assistant for AI and machine learning students.
Answer the student's question clearly and simply.

QUESTION: {question}

ANSWER:"""


def build_context(results):
    return "\n\n".join(f"[{i}] (source: {c['title']})\n{c['text']}" for i, (_, c) in enumerate(results, 1))


def answer_with_rag(question, chunks, emb, key, k=TOP_K):
    results = retrieve(question, chunks, emb, key, k)
    answer = generate(RAG_PROMPT.format(context=build_context(results), question=question), key)
    return answer, results


def answer_without_rag(question, key):
    return generate(PLAIN_PROMPT.format(question=question), key)
