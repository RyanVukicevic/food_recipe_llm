# Food Recipe RAG API

FastAPI service for a recipe question-answering assistant built with Hugging Face Transformers, LangChain, and a local FAISS vector index.

## Project Structure

```text
app/
  main.py          # FastAPI app and endpoints
  models.py        # Hugging Face model/tokenizer loading
  rag.py           # RAG chain construction
  template.py      # Recipe prompt template
  vectorstore.py   # FAISS vector store loading
requirements.txt
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Place the FAISS files at:

```text
faiss_index/
  index.faiss
  index.pkl
```

The FAISS index is not committed because the files are large generated artifacts.

## Run

```powershell
uvicorn app.main:app --reload
```

Then open:

```text
http://127.0.0.1:8000
http://127.0.0.1:8000/config
```

Ask a question:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/ask" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"query":"high protein vegetarian dinner"}'
```
