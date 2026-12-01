"""StudyMate - Streamlit chat UI.   Run:  streamlit run app.py"""
import sys, os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))
import streamlit as st
import rag

# ---------------------------------------------------------------- Page Config
st.set_page_config(
    page_title="StudyMate — AI Study Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------------- Elegant & Polished UI Styling
ELEGANT_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

/* Typography */
html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

code, pre {
    font-family: 'JetBrains Mono', monospace !important;
}

/* Background Atmosphere */
.stApp {
    background-color: #0d111c;
    background-image: 
        radial-gradient(at 0% 0%, rgba(99, 102, 241, 0.12) 0px, transparent 45%),
        radial-gradient(at 100% 0%, rgba(168, 85, 247, 0.1) 0px, transparent 40%),
        radial-gradient(at 50% 100%, rgba(59, 130, 246, 0.08) 0px, transparent 45%);
    background-attachment: fixed;
}

/* Polished Hero Banner */
.hero-card {
    position: relative;
    padding: 1.8rem 2.2rem;
    border-radius: 20px;
    background: linear-gradient(135deg, rgba(30, 41, 59, 0.45) 0%, rgba(15, 23, 42, 0.65) 100%);
    border: 1px solid rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(16px);
    box-shadow: 0 16px 36px -10px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.1);
    margin-bottom: 1.8rem;
    overflow: hidden;
}

.hero-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: linear-gradient(90deg, #6366f1, #a855f7, #ec4899);
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 0.25rem 0.75rem;
    border-radius: 30px;
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    background: rgba(99, 102, 241, 0.15);
    color: #818cf8;
    border: 1px solid rgba(99, 102, 241, 0.3);
    margin-bottom: 0.6rem;
}

.hero-title {
    font-size: 2.2rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    margin: 0;
    background: linear-gradient(135deg, #ffffff 40%, #cbd5e1 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-title span {
    background: linear-gradient(135deg, #818cf8 0%, #c084fc 60%, #f472b6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-desc {
    color: #94a3b8;
    font-size: 0.98rem;
    margin-top: 0.5rem;
    margin-bottom: 0;
    line-height: 1.6;
    max-width: 850px;
}

/* Sidebar Custom Styling */
[data-testid="stSidebar"] {
    background: rgba(13, 17, 28, 0.85);
    backdrop-filter: blur(20px);
    border-right: 1px solid rgba(255, 255, 255, 0.06);
}

.sidebar-title {
    font-size: 0.82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #818cf8;
    margin-top: 0.6rem;
    margin-bottom: 0.8rem;
    display: flex;
    align-items: center;
    gap: 6px;
}

/* Chat Messages */
[data-testid="stChatMessage"] {
    background: rgba(22, 29, 47, 0.55);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 16px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 0.9rem;
    backdrop-filter: blur(10px);
    box-shadow: 0 4px 16px -2px rgba(0, 0, 0, 0.25);
}

/* Source Box Styling */
.source-box {
    background: rgba(11, 15, 26, 0.7);
    border-left: 3px solid #6366f1;
    border-radius: 0 10px 10px 0;
    padding: 1rem 1.2rem;
    margin: 0.4rem 0;
    font-size: 0.92rem;
    line-height: 1.65;
    color: #cbd5e1;
    border-top: 1px solid rgba(255, 255, 255, 0.04);
    border-right: 1px solid rgba(255, 255, 255, 0.04);
    border-bottom: 1px solid rgba(255, 255, 255, 0.04);
}

.source-meta {
    font-size: 0.78rem;
    color: #94a3b8;
    margin-top: 0.5rem;
    display: flex;
    align-items: center;
    gap: 6px;
}

/* Expanders */
div[data-testid="stExpander"] {
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 12px !important;
    background: rgba(18, 24, 38, 0.4) !important;
    overflow: hidden !important;
    margin-top: 0.5rem !important;
}

/* Chat Input Bar */
div[data-testid="stChatInput"] {
    background: rgba(15, 23, 42, 0.8) !important;
    border: 1px solid rgba(99, 102, 241, 0.3) !important;
    border-radius: 18px !important;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35) !important;
    backdrop-filter: blur(14px) !important;
}

div[data-testid="stChatInput"]:focus-within {
    border-color: #818cf8 !important;
    box-shadow: 0 8px 28px rgba(99, 102, 241, 0.25) !important;
}

/* Buttons */
.stButton button {
    border-radius: 10px !important;
    font-weight: 600 !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    transition: all 0.2s ease !important;
}

.stButton button:hover {
    transform: translateY(-1px) !important;
    border-color: rgba(99, 102, 241, 0.4) !important;
    box-shadow: 0 4px 12px rgba(99, 102, 241, 0.2) !important;
}
</style>
"""
st.markdown(ELEGANT_CSS, unsafe_allow_html=True)

# ---------------------------------------------------------------- Hero Header
st.markdown("""
<div class="hero-card">
    <div class="hero-badge">⚡ Intelligent RAG Engine</div>
    <h1 class="hero-title">StudyMate <span>Workspace</span></h1>
    <p class="hero-desc">
        Your AI study companion for AI & Machine Learning. Every answer is retrieved and synthesized directly from course materials with exact source matching and similarity scores.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------- Sidebar
with st.sidebar:
    st.markdown('<div class="sidebar-title">⚙️ Control Center</div>', unsafe_allow_html=True)
    key_in = st.text_input(
        "Gemini API Key",
        type="password",
        placeholder="Paste your API key...",
        help="Paste your Gemini API key or declare GOOGLE_API_KEY in .env file."
    )
    k = st.slider("Chunks to retrieve (Top-K)", min_value=1, max_value=10, value=rag.TOP_K)
    
    col_t1, col_t2 = st.columns(2)
    with col_t1:
        show_src = st.toggle("Sources", value=True, help="Show retrieved document excerpts")
    with col_t2:
        compare = st.toggle("Compare", value=False, help="Show answer from plain Gemini without RAG")
        
    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ---------------------------------------------------------------- Auth Verification
try:
    key = rag.get_api_key(key_in or None)
except RuntimeError:
    st.info("👋 **Welcome to StudyMate!** Please enter your **Google Gemini API Key** in the sidebar to get started.")
    st.stop()

# ---------------------------------------------------------------- Knowledge Base Loader
@st.cache_resource(show_spinner="⚡ Connecting to vector knowledge base...")
def get_index():
    if not (rag.INDEX_DIR / "embeddings.npy").exists():
        return None
    return rag.load_index()

index = get_index()
if index is None:
    st.warning("⚠️ Knowledge base not indexed yet.")
    if st.button("🚀 Build Vector Index Now (~1 min)", type="primary"):
        with st.spinner("Embedding documents into semantic vector space..."):
            rag.build_index(key)
        st.cache_resource.clear()
        st.rerun()
    st.stop()

chunks, emb = index

# ---------------------------------------------------------------- Sidebar Stats & Quick Questions
with st.sidebar:
    st.markdown("<hr style='border-color: rgba(255,255,255,0.06); margin: 1.2rem 0;'/>", unsafe_allow_html=True)
    st.markdown('<div class="sidebar-title">📊 Knowledge Base</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Documents", len({c['doc'] for c in chunks}))
    with c2:
        st.metric("Total Chunks", len(chunks))
        
    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown('<div class="sidebar-title">💡 Quick Questions</div>', unsafe_allow_html=True)
    example_questions = [
        "What is the difference between supervised and unsupervised learning?",
        "What is overfitting and how can I reduce it?",
        "How does a convolutional neural network work?",
        "What is cross-validation and why is it essential?",
        "Explain the bias-variance tradeoff."
    ]
    for q in example_questions:
        if st.button(f"👉 {q}", key=f"q_{hash(q)}", use_container_width=True):
            st.session_state["queued_query"] = q
            st.rerun()

# ---------------------------------------------------------------- Chat History & Source Rendering
if "messages" not in st.session_state:
    st.session_state.messages = []

def render_sources(results):
    st.markdown("<p style='font-size:0.85rem; color:#818cf8; font-weight:700; text-transform:uppercase; margin-top:0.8rem; margin-bottom:0.3rem;'>📚 Grounded Sources</p>", unsafe_allow_html=True)
    for i, (score, c) in enumerate(results, 1):
        pct = score * 100
        # Expander with clean title and similarity badge
        with st.expander(f"📑 [{i}] {c.get('title', 'Document')}  •  Similarity: {pct:.1f}%"):
            st.markdown(f'<div class="source-box">{c["text"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="source-meta">📁 <b>Source File:</b> <code>{c.get("doc", "Knowledge Base")}</code></div>', unsafe_allow_html=True)

for m in st.session_state.messages:
    with st.chat_message(m["role"], avatar="👤" if m["role"] == "user" else "✨"):
        st.markdown(m["content"])
        if m.get("plain"):
            with st.expander("⚖️ Comparative View: Plain Gemini (No RAG)"):
                st.markdown(m["plain"])
        if m.get("sources") and show_src:
            render_sources(m["sources"])

# ---------------------------------------------------------------- Chat Input Handling
queued_input = st.session_state.pop("queued_query", None)
question = st.chat_input("Ask a question about AI, ML, architectures, algorithms...") or queued_input

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user", avatar="👤"):
        st.markdown(question)
        
    with st.chat_message("assistant", avatar="✨"):
        try:
            with st.spinner("🧠 Searching knowledge base & synthesizing response..."):
                answer, results = rag.answer_with_rag(question, chunks, emb, key, k)
            st.markdown(answer)
            
            plain = None
            if compare:
                with st.spinner("⚖️ Asking plain Gemini for baseline comparison..."):
                    plain = rag.answer_without_rag(question, key)
                with st.expander("⚖️ Comparative View: Plain Gemini (No RAG)"):
                    st.markdown(plain)
                    
            if show_src:
                render_sources(results)
                
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": results,
                "plain": plain
            })
        except Exception as e:
            st.error(f"Something went wrong: {e}")
