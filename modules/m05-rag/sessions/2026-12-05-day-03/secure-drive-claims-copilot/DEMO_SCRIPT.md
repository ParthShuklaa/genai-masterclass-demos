# Trainer demo script – SecureDrive Claims Copilot (25–30 min)

**Before class:** run the app once with your OpenRouter key and check one question works. Keep the key in `.env` only, and never show the `.env` file on screen.

| Step | Do | Point out |
|---|---|---|
| 1 | Show the folder in VS Code: `data/`, `prompts.py`, `rag.py`, `app.py` | Same RAG as the notebook, now split into a real app: data, prompts, logic, UI |
| 2 | Open `rag.py` → `call_llm()` | OpenRouter uses the OpenAI SDK with a different `base_url`, so one key reaches many models. Retry loop from M03 |
| 3 | Tab 1, question "flooded road" | Answer cites **Add-on Covers Guide A2**: engine water damage is covered only with Engine Protect |
| 4 | Tab 1, "premium for a new SUV" | Abstains before calling the model, so no cost. MIN_SCORE in action |
| 5 | Tab 1, raise Temperature to 0.9 and ask again | Watch whether the JSON shape or citations drift; that's why grounded apps use 0 |
| 6 | Tab 2, "Flooded engine (no Engine Protect)" | **Step 1** turns free text into JSON facts. **Step 2** checks the facts against clauses → likely not covered, with reasons and deductions |
| 7 | Tab 2, "Theft reported late" | Missing or late facts lead to `needs_review`. The AI pre-assesses; a human decides |
| 8 | Tab 3, compare two models on the same question | Same clauses, different behaviour: citation accuracy, JSON discipline, speed, tokens |
| 9 | Tab 4, show the last prompt | Nothing hidden: rules + numbered clauses + question |
| 10 | Edit `ANSWER_SYSTEM`, save; Streamlit asks to re-run | Prompt engineering changes behaviour without touching code |

**Discussion:** Which parts are deterministic code (retrieval, threshold, JSON parsing) and which depend on the model? Where must a human stay in the loop for insurance?
