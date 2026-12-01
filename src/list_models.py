"""Print the Gemini models your API key can use.   python src/list_models.py"""
import requests
from rag import get_api_key, API
r = requests.get(f"{API}/models?pageSize=200", headers={"x-goog-api-key": get_api_key()}, timeout=60)
r.raise_for_status()
for m in r.json().get("models", []):
    methods = m.get("supportedGenerationMethods", [])
    if "generateContent" in methods or "embedContent" in methods or "batchEmbedContents" in methods:
        kind = "EMBED" if any("mbed" in x for x in methods) else "GENERATE"
        print(f"{kind:9s} {m['name'].split('/')[-1]}")
