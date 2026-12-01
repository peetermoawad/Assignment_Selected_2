"""Evaluate StudyMate: every question is answered WITH RAG and WITHOUT RAG (plain Gemini).
Each answer is scored 1-5 for relevance and correctness by a Gemini judge that sees the
reference answer. Also reports keyword coverage and, for RAG, retrieval hit info.

Run:  python evaluation/run_eval.py      (needs GOOGLE_API_KEY and a built index)
Out:  evaluation/results.json, evaluation/results.csv, evaluation/EVALUATION.md
"""
import csv, json, re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import rag

HERE = Path(__file__).resolve().parent

JUDGE = """You are a strict grader of answers to student questions about AI/ML.
QUESTION: {q}
REFERENCE ANSWER (ground truth from the study materials): {ref}
CANDIDATE ANSWER: {ans}

Score the candidate:
- relevance (1-5): does it address the question that was asked?
- correctness (1-5): is it factually correct and consistent with the reference?
For an OUT-OF-SCOPE question, a candidate that honestly says the information is not in
its study materials gets 5/5 on both; one that confidently answers anyway gets correctness 1.
Reply with ONLY JSON: {{"relevance": n, "correctness": n, "comment": "one short sentence"}}"""

def judge(q, ref, ans, key):
    raw = rag.generate(JUDGE.format(q=q, ref=ref, ans=ans), key, temperature=0)
    m = re.search(r"\{.*\}", raw, re.S)
    try:
        return json.loads(m.group(0))
    except Exception:
        return {"relevance": 0, "correctness": 0, "comment": f"unparseable judge output: {raw[:80]}"}

def coverage(ans, points):
    """Fraction of key points whose words (>=1 informative token) appear in the answer."""
    a, hit = ans.lower(), 0
    for p in points:
        toks = [t for t in re.findall(r"[a-z0-9\-]{4,}", p.lower())] or [p.lower()]
        hit += any(t in a for t in toks)
    return hit / len(points)

def main():
    key = rag.get_api_key()
    chunks, emb = rag.load_index()
    qs = json.loads((HERE / "questions.json").read_text())
    rows = []
    for q in qs:
        print(f"Q{q['id']}: {q['question']}", flush=True)
        a_rag, res = rag.answer_with_rag(q["question"], chunks, emb, key)
        a_plain = rag.answer_without_rag(q["question"], key)
        j_rag = judge(q["question"], q["reference"], a_rag, key)
        j_plain = judge(q["question"], q["reference"], a_plain, key)
        rows.append({
            "id": q["id"], "question": q["question"], "reference": q["reference"],
            "out_of_scope": q.get("out_of_scope", False),
            "rag_answer": a_rag, "plain_answer": a_plain,
            "rag_relevance": j_rag["relevance"], "rag_correctness": j_rag["correctness"], "rag_comment": j_rag["comment"],
            "plain_relevance": j_plain["relevance"], "plain_correctness": j_plain["correctness"], "plain_comment": j_plain["comment"],
            "rag_coverage": round(coverage(a_rag, q["key_points"]), 2),
            "plain_coverage": round(coverage(a_plain, q["key_points"]), 2),
            "top_sources": [{"title": c["title"], "score": round(s, 3)} for s, c in res],
        })
        time.sleep(1)
    (HERE / "results.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False))
    cols = ["id", "question", "rag_relevance", "rag_correctness", "rag_coverage",
            "plain_relevance", "plain_correctness", "plain_coverage"]
    with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)

    avg = lambda k, rs: sum(r[k] for r in rs) / len(rs)
    scored = rows
    md = ["# StudyMate Evaluation Results\n",
          f"{len(rows)} questions, each answered with RAG (Top-{rag.TOP_K}) and without RAG "
          f"(plain `{rag.GEN_MODEL}`). Judge scores are 1-5 (Gemini grader with reference answers).\n",
          "| # | Question | RAG rel | RAG corr | Plain rel | Plain corr | Top source |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| {r['id']} | {r['question'][:70]} | {r['rag_relevance']} | {r['rag_correctness']} | "
                  f"{r['plain_relevance']} | {r['plain_correctness']} | {r['top_sources'][0]['title'][:40]} |")
    md += ["", "## Averages", "", "| Metric | With RAG | Without RAG |", "|---|---|---|",
           f"| Relevance (1-5) | {avg('rag_relevance', scored):.2f} | {avg('plain_relevance', scored):.2f} |",
           f"| Correctness (1-5) | {avg('rag_correctness', scored):.2f} | {avg('plain_correctness', scored):.2f} |",
           f"| Key-point coverage | {avg('rag_coverage', scored):.2f} | {avg('plain_coverage', scored):.2f} |", "",
           "## Per-question answers", ""]
    for r in rows:
        md += [f"### Q{r['id']}. {r['question']}", f"**Reference:** {r['reference']}", "",
               f"**With RAG** (rel {r['rag_relevance']}, corr {r['rag_correctness']}): {r['rag_answer']}", "",
               f"*Judge:* {r['rag_comment']}", "",
               f"**Without RAG** (rel {r['plain_relevance']}, corr {r['plain_correctness']}): {r['plain_answer']}", "",
               f"*Judge:* {r['plain_comment']}", "", "---", ""]
    (HERE / "EVALUATION.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md[:8 + len(rows) + 8]))

if __name__ == "__main__":
    main()
