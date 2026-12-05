# SecureDrive Claims Copilot – GenAI Masterclass demo (Day 3, M05 extension)

A small Streamlit app that answers motor-insurance questions from fictional policy documents (RAG), returns **structured JSON with clause citations**, pre-checks a claim in **two LLM steps** (extract facts → assess against clauses) and **compares models** side by side through **OpenRouter**.

All company names, clauses and claims are fictional. Use fictional data only.

## Run it in VS Code (10 minutes)

1. **Open the folder:** VS Code → File → Open Folder → `secure-drive-claims-copilot`.
2. **Open a terminal:** Terminal → New Terminal.
3. **Create a virtual environment and install packages:**
   - Windows (PowerShell):
     ```
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     pip install -r requirements.txt
     ```
   - macOS / Linux:
     ```
     python3 -m venv .venv
     source .venv/bin/activate
     pip install -r requirements.txt
     ```
   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.
4. **Add your OpenRouter key:** copy `.env.example` to `.env` and paste your key from https://openrouter.ai/keys. No key? The app still runs in **offline mock mode**.
5. **Start the app:**
   ```
   streamlit run app.py
   ```
   Your browser opens at http://localhost:8501.

## What's inside

| File | What it does |
|---|---|
| `app.py` | Streamlit UI: 4 tabs (Ask, Claim pre-check, Compare models, Under the hood) and the sidebar settings |
| `rag.py` | Retrieval (one chunk per clause, MiniLM embeddings, cosine similarity), OpenRouter call with retries, JSON parsing, offline mock |
| `prompts.py` | All system prompts, demo questions and demo claims. Edit these to experiment |
| `data/policy_docs.py` | 16 fictional clauses across 3 documents: Policy Wording, Add-on Guide, Claims SOP |

## Settings you can change (sidebar)

| Setting | Default | Try |
|---|---|---|
| Model | `openai/gpt-4o-mini` | Any ID from https://openrouter.ai/models (choose "Custom…") |
| TOP_K | 4 | 2 and 8 |
| MIN_SCORE | 0.35 | 0.2 and 0.6 |
| Temperature | 0.0 | 0.7 – does the JSON break? |

Model names and prices on OpenRouter change often; check the models page before class.

## Practice tasks

1. Add a clause to `data/policy_docs.py` (e.g. a "Personal Accident cover" clause) and ask about it.
2. Edit `ANSWER_SYSTEM` in `prompts.py` to also return `"quote": "<exact clause text>"`. Show it in the UI.
3. Write your own claim in the Claim pre-check tab that should come back `needs_review`.
4. Compare two models on the out-of-scope question "What is the premium for a new SUV?". Which one abstains?
