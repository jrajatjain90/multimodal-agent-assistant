from llm import embed, chat
from pdf_store import collection

def ask_pdf(question: str, k: int = 4) -> dict:
    q_vec = embed([question])[0]
    res = collection.query(query_embeddings=[q_vec], n_results=k)
    chunks = res["documents"][0]
    metas = res["metadatas"][0]

    context = "\n\n".join(
        f"[{m['doc']} p{m['page']}]\n{c}" for c, m in zip(chunks, metas)
    )
    answer = chat([
        {"role": "system", "content": "Answer only from the provided context. Cite the page like (p3). If the answer is not in the context, say you could not find it."},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
    ])
    sources = sorted({(m["doc"], m["page"]) for m in metas})
    return {"answer": answer, "sources": sources}