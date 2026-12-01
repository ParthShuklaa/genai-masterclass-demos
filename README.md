# GenAI Masterclass

**A free, hands-on course in Generative AI engineering, built in public, with runnable demos on realistic business scenarios.**

[![tests](https://github.com/ParthShuklaa/genai-masterclass-demos/actions/workflows/tests.yml/badge.svg)](https://github.com/ParthShuklaa/genai-masterclass-demos/actions/workflows/tests.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSE-CONTENT.md)
[![Open M04 in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ParthShuklaa/genai-masterclass-demos/blob/main/modules/m04-embeddings/sessions/2026-11-29-day-02/demos/01-semantic-search/M04_Semantic_Search.ipynb)
![Status: live course](https://img.shields.io/badge/status-live%20%C2%B7%20new%20module%20weekly-brightgreen.svg)

The course goes from prompts to a production-style AI assistant across 14 modules: prompting, LLM APIs, embeddings, RAG, graph RAG, fine-tuning, agents, guardrails and evaluation. Every module ships complete, runnable code on synthetic business data. You learn how each technique works, how to test it and when to use it. There's no confidential data, and the first demos need no API key.

> **This is a live course.** New modules become runnable every week. ⭐ Star or watch the repo to get each release.

## Start here

| If you are... | Start with | You'll get |
|---|---|---|
| **A developer upskilling into GenAI** | [5-minute quickstart](#5-minute-quickstart) → [M04 Embeddings](modules/m04-embeddings/README.md) | Runnable code, tests and a lab you can extend |
| **A student or faculty member** | [Course map](COURSE_MAP.md) → [M04 learner lab](modules/m04-embeddings/sessions/2026-11-29-day-02/demos/01-semantic-search/LEARNER_LAB.md) | Concepts in sequence, plus practice tasks and an FAQ |
| **An L&D or HR leader** | [What the course covers](#what-the-course-covers) → [Run this for your team](#run-this-for-your-team) | A tested curriculum you can run as a cohort, customised to your industry |
| **Preparing for an AI certification** | [Course map](COURSE_MAP.md) (learning objectives per module) | Hands-on grounding for exams such as AI-900, AI-102 and AWS AI Practitioner |

## 5-minute quickstart

**Option A: no install.** Open the M04 notebook in Colab, choose a CPU runtime and run the cells in order.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ParthShuklaa/genai-masterclass-demos/blob/main/modules/m04-embeddings/sessions/2026-11-29-day-02/demos/01-semantic-search/M04_Semantic_Search.ipynb)

**Option B: run locally** (Python 3.11 or later):

```bash
git clone https://github.com/ParthShuklaa/genai-masterclass-demos.git
cd genai-masterclass-demos/modules/m04-embeddings/sessions/2026-11-29-day-02/demos/01-semantic-search

python -m venv .venv
source .venv/bin/activate          # Windows CMD: .venv\Scripts\activate.bat

python 01_keyword_search.py        # no install needed: see why keyword search misses
python -m unittest -v              # offline tests
python -m pip install -r requirements.txt
python 04_semantic_search.py       # semantic search on CPU, no API key
python -m streamlit run app.py     # interactive search app at http://localhost:8501
```

For `affordable running shoes`, expect the Chroma demo to return records 1, 4 and 2, in that order.

## What the course covers

| Module | Status | What you build |
|---|---|---|
| [M01 Foundations](modules/m01-foundations/README.md) | Proposed | Compare rules, retrieval and generation on a product FAQ |
| [M02 Prompt Engineering](modules/m02-prompt-engineering/README.md) | Proposed | Reusable prompts with validated JSON output |
| [M03 LLM APIs](modules/m03-llm-apis/README.md) | Outline | An input-validated, API-backed campaign generator |
| [M04 Embeddings](modules/m04-embeddings/README.md) | ✅ Runnable | Semantic search with ChromaDB and metadata filters |
| [M05 RAG](modules/m05-rag/README.md) | Outline | A policy assistant with citations and abstention |
| [M06 Graph RAG](modules/m06-graph-rag/README.md) | Proposed | Graph-assisted, multi-step answers |
| [M07 Fine-Tuning](modules/m07-fine-tuning/README.md) | Proposed | Prompt baseline vs a small adapted model |
| [M08 Alignment](modules/m08-alignment/README.md) | Proposed | Preference-graded answer comparison |
| [M09 AI Coding](modules/m09-ai-coding/README.md) | Proposed | Assistant-written features, verified by tests |
| [M10 Multimodal](modules/m10-multimodal/README.md) | Proposed | Field extraction from product-label images |
| [M11 Agents](modules/m11-agents/README.md) | Proposed | A tool-using agent with human approval |
| [M12 Guardrails](modules/m12-guardrails/README.md) | Proposed | Schema checks, prompt-injection tests and redaction |
| [M13 Evaluation](modules/m13-evaluation/README.md) | Proposed | Retrieval and answer metrics with regression checks |
| [M14 Capstone](modules/m14-capstone/README.md) | Proposed | A grounded business assistant with an evaluation report |

**Status key:** *Proposed* means planned. *Outline* means the session is scheduled and scoped. *Runnable* means the code, tests and lab are published. See the [course map](COURSE_MAP.md) for learning objectives and the demo sequence.

## How every module is built

- **Complete, runnable demos.** Every demo script and notebook runs end to end. Learner labs add guided practice, and the matching demo code serves as the reference solution.
- **Synthetic business data.** Realistic scenarios, with nothing confidential.
- **Tests first.** Each demo has checks you can run offline, and CI runs them on every change.
- **Practitioner framing.** Each technique comes with when to use it, when not to, and what can go wrong.

## Run this for your team

This course is free to use and adapt (see [Licence](#licence)). If you'd like it delivered as an instructor-led programme for your organisation, as a workshop, a multi-week cohort or a version customised to your industry and tech stack, get in touch:

- 🌐 [parthshuklaa.github.io](https://parthshuklaa.github.io)
- 💼 [LinkedIn](https://www.linkedin.com/in/parth-shukla-09205239/)
- ✉️ [parth.shukla1989@gmail.com](mailto:parth.shukla1989@gmail.com?subject=GenAI%20Masterclass%20for%20our%20team)

## About the instructor

**Parth Shukla** is an AI Transformation Lead and technology trainer with 13+ years of experience. He has trained 10,000+ professionals and students and delivered 100+ enterprise cohorts across GenAI, Azure, Databricks and full-stack development. He is Microsoft Certified (AI Transformation Leader, Azure Developer Associate and more) and AWS Certified AI Practitioner.

## Contributing

Found a bug or have an idea for a scenario? Open an [issue](https://github.com/ParthShuklaa/genai-masterclass-demos/issues). To add a session, follow the [publishing guide](CONTRIBUTING.md).

## Licence

- **Code** is licensed under [MIT](LICENSE).
- **Course content** (notes, labs, FAQs, datasets, slides) is licensed under [CC BY 4.0](LICENSE-CONTENT.md). You're free to use and adapt it, including in your own training, as long as you credit *GenAI Masterclass by Parth Shukla*.
