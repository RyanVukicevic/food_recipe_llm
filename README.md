![Recipe RAG: semantic search meets recipe generation](docs/assets/banner.svg)

<div align="center">

# Recipe Retrieval-Augmented Generation

### From a recipe question to retrieved context to a generated answer.

A Python recipe assistant combining semantic search, a local language model, and a FastAPI interface.

**Hugging Face Transformers · LangChain · FAISS · PyTorch · FastAPI**

[View the presentation](docs/presentation.pdf) · [Explore sample outputs](#sample-outputs) · [Run locally](#run-locally) · [Engineering notes](docs/engineering.md)

**Ryan Vukicevic** · [GitHub](https://github.com/RyanVukicevic)

</div>

---

## Explore in a minute

| See it in action | Follow the engineering | Inspect the implementation |
| :--- | :--- | :--- |
| [Original output gallery](#sample-outputs) | [Architecture](#how-it-works) | [API entry point](app/main.py) |
| [15-slide presentation](docs/presentation.pdf) | [Decisions and tradeoffs](docs/engineering.md) | [Retrieval and generation chain](app/rag.py) |

## Project at a glance

Recipe questions need specific ingredients and directions. This project explores retrieval-augmented generation (RAG): find relevant recipes first, then give that context to a language model to help it produce an answer.

The project brings together data preparation, vector search, prompt iteration, local model inference, and an HTTP API. The presentation documents the original experiments; this repository contains the inference service.

| Component | Implementation |
| :--- | :--- |
| Recipe corpus | **100,000-recipe subset** of RecipeNLG, a dataset of approximately **2.2 million recipes**, as documented in the presentation |
| Embeddings | `all-MiniLM-L6-v2` for recipe and query representations |
| Retrieval | Local FAISS index; **top 3** recipes per query |
| Generation | `microsoft/Phi-3-mini-128k-instruct` via Hugging Face Transformers |
| Orchestration | LangChain retriever → prompt → generation chain |
| Interface | FastAPI with `/ask`, `/config`, and interactive `/docs` |

## What I built

- **Semantic recipe retrieval:** connected a FAISS index to a retriever that supplies relevant recipe text for each question.
- **Context-aware generation:** assembled retrieved documents and the user question into a prompt requesting a title, ingredients, and directions.
- **Prompt and model experiments:** explored lightweight models, output lengths, formatting instructions, and delimiters; documented repetition and instruction-following challenges in the deck.
- **API integration:** exposed the pipeline through a typed request model and a plain-text response endpoint, with a configuration endpoint for inspecting the active model.

The original data preparation combined recipe titles, ingredients, and directions into text blocks. The deck describes this stage; the preprocessing notebook and index-building code are not included here.

## How it works

![Architecture: question to MiniLM embedding, FAISS retrieval, recipe prompt, Phi-3 generation, and API response](docs/assets/architecture.svg)

The service loads the model and existing index at startup. Each request retrieves three documents, joins their text, limits the context to 2,000 characters, and invokes the generation chain. Current settings use a 512-token output budget, sampling enabled, and a temperature of 0.2.

## Sample outputs

These are **original slides from the project presentation**, not newly generated results or benchmark measurements. The deck includes experiments with different output budgets; individual examples are not tied to a recorded configuration. They illustrate recipe generation and the formatting problems explored during development.

### “Tacos Recipe”

The slide shows recipe titles, ingredient lists, and numbered directions across several taco variants.

![Original presentation slide showing sample outputs for Tacos Recipe](docs/assets/slide-13-beige.png)

<details>
<summary><strong>See the spaghetti and ice cream examples</strong></summary>

### “Spaghetti Recipe”

The slide includes multiple recipe variants and an incomplete final recipe, illustrating the need to control output length and response structure.

![Original presentation slide showing sample outputs for Spaghetti Recipe](docs/assets/slide-12-beige.png)

### “Ice Cream Recipe”

The slide includes formatted recipe text alongside raw recipe fields, providing an example for discussing output consistency.

![Original presentation slide showing sample outputs for Ice Cream Recipe](docs/assets/slide-14-beige.png)

</details>

**[Open the complete 15-slide presentation →](docs/presentation.pdf)**

## Engineering lessons

| Decision | Purpose | Tradeoff |
| :--- | :--- | :--- |
| Retrieve before generating | Give the model recipe-specific context | Retrieval does not guarantee a faithful or correct answer |
| Retrieve three recipes | Supply several relevant candidates | Multiple candidates may contribute to multi-recipe responses |
| Bound context to 2,000 characters | Limit prompt size | Character truncation can cut through a recipe or omit later documents |
| Specify sections and an end marker | Give the model a consistent target format | The marker is a prompt instruction, not an enforced stopping rule |
| Separate loading, retrieval, prompting, and API code | Make the pipeline easier to inspect and modify | Startup still requires model downloads and a prebuilt index |

## Run locally

### Prerequisites

- Python and an environment capable of installing `requirements.txt`.
- Internet access for initial Hugging Face downloads, or cached model files.
- Sufficient memory to load the language model; hardware requirements and latency have not been benchmarked here.
- A **trusted, compatible FAISS index**, built with `all-MiniLM-L6-v2` embeddings and recipe document text.

> **Reproducibility status:** the generated index, dataset, and ingestion notebook are not committed, and no index download is provided. A fresh clone cannot serve recipe requests until you supply the index. These commands launch the inference service once those artifacts are available.

```powershell
git clone https://github.com/RyanVukicevic/food_recipe_llm.git
cd food_recipe_llm
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Place the index files in the repository root:

```text
faiss_index/
├── index.faiss
└── index.pkl
```

The loader enables pickle deserialization, so use only index artifacts you created or trust.

Start the API from the repository root:

```powershell
uvicorn app.main:app --reload
```

Open [the interactive API docs](http://127.0.0.1:8000/docs), or send a request:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/ask" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"query":"Tacos Recipe"}'
```

| Method | Route | Response |
| :--- | :--- | :--- |
| `GET` | `/` | `{"status":"ok"}` after initialization |
| `GET` | `/config` | Active model name and maximum new tokens |
| `POST` | `/ask` | Generated recipe as plain text; body: `{"query":"..."}` |
| `GET` | `/docs` | Interactive FastAPI documentation |

## Repository map

```text
app/
├── main.py          # Startup, retriever configuration, HTTP endpoints
├── models.py        # Hugging Face model and tokenizer loading
├── rag.py           # Context formatting and generation chain
├── template.py      # Recipe output prompt
└── vectorstore.py   # MiniLM embeddings and FAISS index loading
docs/
├── presentation.pdf # Original project deck
├── assets/          # Sample-output slides exported from the deck
└── engineering.md   # Implementation details and evidence
requirements.txt
```

## Current scope and next steps

This is a portfolio prototype. The presentation provides qualitative examples; the repository does not establish retrieval accuracy, hallucination reduction, latency, or production readiness. Recipe responses are not validated for dietary constraints or food safety.

- [ ] Publish a reproducible ingestion workflow with dataset selection and index provenance.
- [ ] Add an evaluation set for retrieval relevance, grounding, and recipe-format compliance.
- [ ] Return source recipe metadata alongside answers for traceability.
- [ ] Enforce structured outputs and stopping behavior; avoid cutting recipes mid-context.
- [ ] Pin and validate dependencies, and measure latency and memory on a named environment.

---

Built by [Ryan Vukicevic](https://github.com/RyanVukicevic). See the [engineering notes](docs/engineering.md) for implementation evidence and the [presentation](docs/presentation.pdf) for the original project walkthrough.
