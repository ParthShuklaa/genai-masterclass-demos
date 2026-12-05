"""SecureDrive Claims Copilot – Streamlit UI.  Run:  streamlit run app.py"""
import json

import streamlit as st

import prompts
import rag

st.set_page_config(page_title="SecureDrive Claims Copilot", page_icon="🚗", layout="wide")
st.title("🚗 SecureDrive Claims Copilot")
st.caption("RAG + structured JSON + claim pre-assessment on fictional motor insurance documents · GenAI Masterclass demo")

# ------------------------------------------------------------------ Sidebar settings (change these live)
with st.sidebar:
    st.header("⚙️ Settings")
    if rag.has_key():
        st.success("OpenRouter key found")
    else:
        st.warning("No OPENROUTER_API_KEY in .env – running in offline mock mode")
    MODELS = ["openai/gpt-4o-mini", "google/gemini-2.0-flash-001", "meta-llama/llama-3.3-70b-instruct"]
    model = st.selectbox("Model", MODELS + ["Custom…"])
    if model == "Custom…":
        model = st.text_input("Any model ID from openrouter.ai/models", "mistralai/mistral-small-3.2-24b-instruct")
    top_k = st.slider("TOP_K (clauses retrieved)", 1, 8, 4)
    min_score = st.slider("MIN_SCORE (abstain below)", 0.0, 1.0, 0.35, 0.05)
    temperature = st.slider("Temperature", 0.0, 1.0, 0.0, 0.1)
    st.caption(f"Embedder: {rag.EMBEDDER} · {len(rag.CLAUSES)} clauses indexed")

tab1, tab2, tab3, tab4 = st.tabs(["💬 Ask the policy", "🧾 Claim pre-check", "⚖️ Compare models", "🔍 Under the hood"])


def show_hits(hits):
    for h in hits:
        st.markdown(f"**[{h['tag']}]** · score `{h['score']}`  \n{h['text']}")


# ------------------------------------------------------------------ Tab 1: grounded Q&A with JSON output
with tab1:
    q = st.selectbox("Pick a demo question or type your own below", prompts.DEMO_QUESTIONS)
    q = st.text_input("Question", q)
    if st.button("Ask", type="primary"):
        with st.spinner("Retrieving clauses and asking the model…"):
            result, trace = rag.answer_question(q, model, top_k, min_score, temperature)
        left, right = st.columns([3, 2])
        with left:
            if "error" in result:
                st.error(f"{result['error']} – raw reply below")
                st.code(result.get("raw", ""))
            else:
                (st.warning if result.get("needs_human") else st.success)(result.get("answer", ""))
                st.write("**Citations:**", ", ".join(result.get("citations", [])) or "none")
                st.write(f"**Confidence:** {result.get('confidence')} · **Needs human:** {result.get('needs_human')}")
                st.caption(result.get("reason", ""))
            st.json(result, expanded=False)
        with right:
            st.subheader("Retrieved clauses")
            show_hits(trace["hits"])
            if trace.get("usage"):
                st.caption(f"Tokens: {trace['usage']} · {trace['seconds']} s")
        st.session_state["last_prompt"] = trace.get("prompt")

# ------------------------------------------------------------------ Tab 2: two-step claim pre-assessment
with tab2:
    name = st.selectbox("Demo claim", list(prompts.DEMO_CLAIMS))
    claim = st.text_area("Claim description (fictional only)", prompts.DEMO_CLAIMS[name], height=130)
    if st.button("Pre-check claim", type="primary"):
        with st.spinner("Step 1: extracting facts · Step 2: checking clauses…"):
            decision, trace = rag.check_claim(claim, model, max(top_k, 6), temperature)
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Step 1 – Extracted facts (JSON)")
            st.json(trace["facts"])
        with c2:
            st.subheader("Step 2 – Pre-assessment")
            outcome = decision.get("pre_assessment", "needs_review")
            {"likely_covered": st.success, "likely_not_covered": st.error}.get(outcome, st.warning)(
                f"{outcome.replace('_', ' ').upper()} – a human claims officer makes the final decision")
            for label in ["reasons", "deductions", "documents_needed", "next_steps"]:
                if decision.get(label):
                    st.markdown(f"**{label.replace('_', ' ').title()}**")
                    for item in decision[label]:
                        st.markdown(f"- {item}")
        with st.expander("Clauses used"):
            show_hits(trace["hits"])
        st.session_state["last_prompt"] = trace.get("prompt")

# ------------------------------------------------------------------ Tab 3: same question, two models
with tab3:
    cq = st.text_input("Question to compare", prompts.DEMO_QUESTIONS[0])
    m1 = st.selectbox("Model A", MODELS, index=0)
    m2 = st.selectbox("Model B", MODELS, index=2)
    if st.button("Compare", type="primary"):
        cols = st.columns(2)
        for col, m in zip(cols, [m1, m2]):
            with col, st.spinner(m):
                result, trace = rag.answer_question(cq, m, top_k, min_score, temperature)
                st.markdown(f"**{m}**")
                st.json(result)
                if trace.get("usage"):
                    st.caption(f"Tokens: {trace['usage'].get('total_tokens')} · {trace['seconds']} s")
        st.info("Discuss: same clauses, different models. Which one cites correctly, stays in JSON and abstains when it should?")

# ------------------------------------------------------------------ Tab 4: transparency
with tab4:
    st.subheader("Last prompt sent to the model")
    st.code(st.session_state.get("last_prompt") or "Run a question or claim first.", language="text")
    st.subheader("System prompts (edit them in prompts.py)")
    for label in ["ANSWER_SYSTEM", "EXTRACT_SYSTEM", "DECIDE_SYSTEM"]:
        with st.expander(label):
            st.code(getattr(prompts, label), language="text")
