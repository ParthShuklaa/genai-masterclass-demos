"""Core logic: retrieval, OpenRouter calls and JSON handling. The Streamlit UI (app.py) only calls these functions."""
import json
import os
import re
import time

import numpy as np
from dotenv import load_dotenv

from data.policy_docs import DOCUMENTS
import prompts

load_dotenv()                                   # reads OPENROUTER_API_KEY from the .env file

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# ------------------------------------------------------------------ 1. Chunks = one clause each
CLAUSES = [
    {"tag": f"{doc} {no}", "doc": doc, "clause": no, "text": text}
    for doc, clauses in DOCUMENTS.items()
    for no, text in clauses.items()
]

# ------------------------------------------------------------------ 2. Embeddings (semantic, with offline fallback)
try:
    from sentence_transformers import SentenceTransformer
    _model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

    def embed(texts):
        return np.array(_model.encode(texts, normalize_embeddings=True))

    EMBEDDER = "all-MiniLM-L6-v2 (semantic)"
except Exception:                               # no internet for the model -> keyword fallback
    from sklearn.feature_extraction.text import TfidfVectorizer
    _tfidf = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True).fit([c["text"] for c in CLAUSES])

    def embed(texts):
        m = _tfidf.transform(texts).toarray()
        return m / np.clip(np.linalg.norm(m, axis=1, keepdims=True), 1e-9, None)

    EMBEDDER = "TF-IDF fallback (keyword, offline)"

CLAUSE_VECTORS = embed([c["text"] for c in CLAUSES])


def retrieve(question, top_k=4):
    """Return the top_k clauses with their cosine similarity score."""
    scores = CLAUSE_VECTORS @ embed([question])[0]
    best = np.argsort(-scores)[:top_k]
    return [{**CLAUSES[i], "score": round(float(scores[i]), 3)} for i in best]


def format_sources(hits):
    return "\n".join(f"[{h['tag']}] {h['text']}" for h in hits)


# ------------------------------------------------------------------ 3. LLM call through OpenRouter
def has_key():
    return bool(os.getenv("OPENROUTER_API_KEY"))


def call_llm(system, user, model, temperature=0.0):
    """Call any OpenRouter model with the OpenAI SDK. Returns (text, usage dict, seconds)."""
    from openai import OpenAI
    client = OpenAI(base_url=OPENROUTER_BASE_URL, api_key=os.getenv("OPENROUTER_API_KEY"))
    start = time.time()
    for attempt in range(3):                    # simple retry, as in M03
        try:
            r = client.chat.completions.create(
                model=model,
                temperature=temperature,
                messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            )
            usage = r.usage.model_dump() if r.usage else {}
            return r.choices[0].message.content, usage, round(time.time() - start, 2)
        except Exception as err:
            if attempt == 2:
                raise
            time.sleep(2 * (attempt + 1))


def parse_json(text):
    """Models sometimes wrap JSON in ``` fences or add words; pull out the first {...} block."""
    match = re.search(r"\{.*\}", text or "", re.S)
    if not match:
        return {"error": "No JSON found", "raw": text}
    try:
        return json.loads(match.group(0))
    except json.JSONDecodeError:
        return {"error": "Invalid JSON", "raw": text}


# ------------------------------------------------------------------ 4. Offline mock (no key) so the UI always works
def _mock_answer(question, hits):
    top = hits[0]
    return {
        "answer": top["text"],
        "citations": [top["tag"]],
        "confidence": "medium",
        "needs_human": False,
        "reason": "Offline mock: returns the best-matching clause. Add an OpenRouter key for a real model.",
    }


def _mock_extract(claim):
    t = claim.lower()
    num = lambda pat: (float(m.group(1).replace(",", "")) if (m := re.search(pat, t)) else None)
    incident = "theft" if "stolen" in t or "theft" in t else "flood" if "flood" in t else "accident" if any(w in t for w in ["hit", "collision", "accident"]) else "other"
    hours = num(r"(\d+)\s*hours?") or (num(r"(\d+)\s*days?") or 0) * 24 or None
    return {
        "incident_type": incident,
        "cause": incident,
        "car_age_years": num(r"(\d+(?:\.\d+)?)-year-old") or num(r"(\d+(?:\.\d+)?) years? old"),
        "engine_cc": num(r"(\d{3,4})\s*cc"),
        "add_ons": [a for a in ["Zero Depreciation", "Engine Protect", "Roadside Assistance", "Return to Invoice"] if a.lower() in t and f"no {a.lower()}" not in t],
        "driver_has_valid_licence": True if "valid licence" in t else None,
        "alcohol_or_drugs": False if "no alcohol" in t else None,
        "network_garage": False if "non-network" in t else True if "network garage" in t else None,
        "estimated_amount_inr": num(r"inr\s*([\d,]+)"),
        "hours_since_incident": hours,
    }


def _mock_decide(facts, hits):
    reasons, outcome = [], "needs_review"
    if facts["incident_type"] == "flood" and "Engine Protect" not in facts["add_ons"]:
        outcome = "likely_not_covered"
        reasons.append("Engine damage from water ingression without Engine Protect is consequential loss [Add-on Covers Guide 2026 A2]")
    if facts["incident_type"] == "theft" and (facts["hours_since_incident"] or 0) > 24:
        reasons.append("Theft must be intimated within 24 hours; late intimation needs review [Claims Process SOP C1]")
    if facts["incident_type"] == "accident":
        outcome = "likely_covered"
        reasons.append("Accidental collision damage is covered under Own Damage [Private Car Policy Wording v2.1 1.1]")
    return {
        "pre_assessment": outcome,
        "reasons": reasons or ["Offline mock could not decide; add an OpenRouter key."],
        "deductions": ["Compulsory deductible applies [Private Car Policy Wording v2.1 3.1]"],
        "documents_needed": ["Claim form, RC, driving licence, policy copy, repair estimate [Claims Process SOP C3]"],
        "next_steps": ["Claims officer to review"],
        "needs_human": True,
    }


# ------------------------------------------------------------------ 5. The two features
def answer_question(question, model, top_k=4, min_score=0.35, temperature=0.0):
    hits = retrieve(question, top_k)
    trace = {"hits": hits, "prompt": None, "usage": None, "seconds": None, "raw": None}
    if hits[0]["score"] < min_score:            # abstain BEFORE paying for a model call
        result = {"answer": "Not covered in the provided documents.", "citations": [], "confidence": "low",
                  "needs_human": True, "reason": f"Best match {hits[0]['score']} is below MIN_SCORE {min_score}."}
        return result, trace
    user = f"Clauses:\n{format_sources(hits)}\n\nQuestion: {question}"
    trace["prompt"] = prompts.ANSWER_SYSTEM + "\n\n" + user
    if not has_key():
        return _mock_answer(question, hits), trace
    text, usage, secs = call_llm(prompts.ANSWER_SYSTEM, user, model, temperature)
    trace.update(usage=usage, seconds=secs, raw=text)
    return parse_json(text), trace


def check_claim(claim, model, top_k=6, temperature=0.0):
    """Step 1: extract facts as JSON. Step 2: retrieve clauses for those facts and pre-assess."""
    trace = {}
    if has_key():
        text, usage1, s1 = call_llm(prompts.EXTRACT_SYSTEM, claim, model, temperature)
        facts = parse_json(text)
    else:
        facts, usage1, s1 = _mock_extract(claim), None, None
    # Build a search query from the claim AND the extracted facts, so retrieval finds exclusions too
    query = claim + " " + " ".join(str(v) for v in facts.values() if v not in (None, [], ""))
    hits = retrieve(query, top_k)
    user = f"Extracted facts:\n{json.dumps(facts, indent=2)}\n\nClauses:\n{format_sources(hits)}"
    if has_key():
        text, usage2, s2 = call_llm(prompts.DECIDE_SYSTEM, user, model, temperature)
        decision = parse_json(text)
    else:
        decision, usage2, s2 = _mock_decide(facts, hits), None, None
    trace.update(facts=facts, hits=hits, prompt=prompts.DECIDE_SYSTEM + "\n\n" + user,
                 usage=[usage1, usage2], seconds=[s1, s2])
    return decision, trace
