"""Chunk all documents and embed them with Gemini. Run once (needs GOOGLE_API_KEY)."""
from rag import get_api_key, build_index
if __name__ == "__main__":
    chunks, emb = build_index(get_api_key())
    print("Index saved:", emb.shape)
