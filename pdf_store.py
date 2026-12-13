import fitz
import chromadb
from llm import embed

db = chromadb.PersistentClient(path="chroma_data")
collection = db.get_or_create_collection("docs")

def chunk_text(text: str, size: int = 800, overlap: int = 150) -> list[str]:
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks

def index_pdf(path: str, doc_name: str) -> int:
    doc = fitz.open(path)
    ids, texts, metas = [], [], []
    for page_no, page in enumerate(doc, start=1):
        for i, ch in enumerate(chunk_text(page.get_text())):
            if ch.strip():
                ids.append(f"{doc_name}-p{page_no}-c{i}")
                texts.append(ch)
                metas.append({"doc": doc_name, "page": page_no})
    for i in range(0, len(texts), 32):
        collection.upsert(
            ids=ids[i:i + 32],
            documents=texts[i:i + 32],
            embeddings=embed(texts[i:i + 32]),
            metadatas=metas[i:i + 32],
        )
    return len(texts)