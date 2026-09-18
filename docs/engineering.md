# Engineering notes

## Implementation and evidence

| Topic | Evidence | Scope |
| :--- | :--- | :--- |
| Corpus size | Presentation, slide 4 | Approximately 2.2M recipes in RecipeNLG; a 100k subset used for this project |
| Data formatting | Presentation, slide 4 | Title, ingredients, and directions combined into a text block; ingestion code not included |
| Embeddings | [vectorstore.py](../app/vectorstore.py) | Loads an existing FAISS index with all-MiniLM-L6-v2 embeddings |
| Retrieval | [main.py](../app/main.py) | Top three documents per query |
| Context | [rag.py](../app/rag.py) | Joins document text, then truncates to 2,000 characters |
| Model | [models.py](../app/models.py) | Active model is Phi-3 Mini; comments list alternative model experiments |
| Generation | [rag.py](../app/rag.py) | 512 maximum new tokens, temperature 0.2, sampling enabled |
| Prompt iteration | Presentation, slides 9–10; [template.py](../app/template.py) | Sections, delimiters, and stricter instructions explored |
| API | [main.py](../app/main.py) | Plain-text answer endpoint and model configuration endpoint |
| Demonstrations | Presentation, slides 12–14 | Qualitative examples without per-example configurations or quantitative benchmarks |

## Runtime behavior

Model and index loading happen at module import, before requests are served. The implementation does not configure quantization or explicit GPU placement. Startup and generation costs depend on the environment.

Retrieved context is a character-limited concatenation, not token-aware packing. The 2,000-character limit is independent of the model's advertised context window. It can truncate documents and does not guarantee that all three recipes remain in the prompt.

The prompt includes `(END OF RECIPE)`, but the pipeline does not register it as a stopping sequence. Sampling is enabled, so results can vary. The API splits generated text on `Answer:` and selects the final segment, falling back to the trailing 1,200 characters if that segment is empty.

Answers do not include retrieval scores, source IDs, or citations. Grounding and output structure are intended behaviors, not verified guarantees.

## Reproducing the original work

The deck describes Colab prototyping and a 100k-recipe subset. This repository contains inference code, not the notebook, dataset selection, preprocessing/chunking implementation, or generated FAISS artifacts. Recreating the exact original index and sample outputs is therefore not possible from this checkout alone.

A future update should include the ingestion workflow, subset-selection procedure, embedding configuration, dependency versions, and per-example generation settings. Index provenance matters because the loader enables pickle deserialization.

The deck's launch command references `app.server`; the current repository uses **`uvicorn app.main:app --reload`**. The README follows the current code.

## Interpreting the demonstrations

The original slides preserve the experiments as presented. They show recipe structure alongside multiple-recipe outputs, incomplete text, and raw recipe formatting. These are useful observations for explaining prompt iteration, but do not measure retrieval quality or compare RAG against a non-RAG baseline.

An evaluation could separately measure retrieval relevance, use of retrieved ingredients, complete output sections, single-recipe compliance, and latency. Those measurements have not been added or claimed here.
