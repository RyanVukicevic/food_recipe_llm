from pathlib import Path
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

def load_faiss(path: str = "faiss_index", embedding_model: str = "all-MiniLM-L6-v2"):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(
            f"FAISS index not found at '{p}'. Download it and place it at ./faiss_index/"
        )

    embeddings = HuggingFaceEmbeddings(model_name=embedding_model)
    return FAISS.load_local(
        str(p),
        embeddings,
        allow_dangerous_deserialization=True
    )




