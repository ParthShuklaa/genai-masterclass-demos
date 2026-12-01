# M04 classroom kit

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ParthShuklaa/genai-masterclass-demos/blob/main/modules/m04-embeddings/sessions/2026-11-29-day-02/demos/01-semantic-search/M04_Semantic_Search.ipynb)

Business problem: find relevant marketing knowledge even when wording differs. Synthetic dataset, 15 records. Python 3.11 recommended.

## Learner lab

Work through the [guided lab](LEARNER_LAB.md) and complete the TODOs in [learner_starter.py](learner_starter.py) with one prompt at a time. The lab uses the same 15 marketing records and runs locally on CPU.

Review the [marketing search FAQ](FAQ.md) for core questions, answers, and workplace examples.
## Windows CMD (also VS Code CMD terminal)
Open this demo folder in VS Code or CMD and run:
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
python 01_keyword_search.py
python 02_cosine_similarity.py
python -m unittest -v
python -m pip install -r requirements.txt
python 03_embeddings.py
python 04_semantic_search.py
python 05_chromadb.py
python 06_metadata_filter.py
python -m streamlit run app.py
```
VS Code: select .venv interpreter; choose Command Prompt terminal. Open http://localhost:8501 for app.
Linux: use python3 -m venv .venv and source .venv/bin/activate, then same Python commands. Use authorized remote preview if applicable.
Colab: click the **Open in Colab** badge above (or upload M04_Semantic_Search.ipynb), select CPU, run cells in order. No local files needed.
## Classroom sequence
7:00 recap; 7:15 keyword search (predict no exact matches); 7:35 vectors; 8:00 cosine (expect 1,0,-1); 8:20 break; 8:30 embeddings (expect 15 x 384) and ranking; 8:55 ChromaDB and filtering; 9:20 app; 9:40 practice; 9:50 recap.
## Troubleshooting
First model download and pip need network. If unavailable, run demos 01/02 and tests offline. If import fails check python -m pip --version and selected interpreter. ChromaDB uses 1.x configuration; do not mix older API examples. Database is in memory, not persistent. Similarity is not probability; distance lower is closer. No LLM generation or API key required.
## Practice
Replace dataset with 10-15 synthetic HR or support records. Compare three queries, top-K and category filters; document misses and explain limitations. Do not use confidential data.
## Verification
Offline tests and syntax checked during packaging. External dependencies, model download, ChromaDB, Streamlit and hosted Colab require runtime verification.
