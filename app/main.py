from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.models import load_llm
from app.vectorstore import load_faiss
from app.rag import build_rag

from app.models import MODEL_NAME
from app.rag import MAX_TOKENS

app = FastAPI()

model, tokenizer = load_llm()
db = load_faiss()
retriever = db.as_retriever(search_kwargs={"k": 3})
rag_chain = build_rag(model, tokenizer, retriever)

class AskRequest(BaseModel):
    query: str

from fastapi import HTTPException
import traceback

@app.get("/")
def health():
    return {"status": "ok"}

from fastapi.responses import PlainTextResponse
from fastapi import HTTPException
import traceback

@app.post("/ask", response_class=PlainTextResponse)
def ask(req: AskRequest):
    try:
        result = rag_chain.invoke(req.query)
        text = result.content if hasattr(result, "content") else str(result)

        parts = text.split("Answer:")
        answer = parts[-1].strip()

        # fallback: if model didn't generate after Answer:
        if not answer:
            answer = text.strip()[-1200:]

        return answer

    except Exception as e:
        print("ERROR in /ask:", repr(e))
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
    

@app.get("/config")
def get_config():
    return {
        "model_name": MODEL_NAME,
        "max_new_tokens": MAX_TOKENS
    }

