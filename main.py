import os
import shutil
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from pdf_store import index_pdf
from rag import ask_pdf
from inspect_image import inspect_image
from report_agent import write_report
from action_agent import draft_ticket
from ticket import set_status, list_tickets

app = FastAPI(title="Multimodal Assistant")

os.makedirs("uploads", exist_ok=True)

class AskBody(BaseModel):
    question: str

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    path = os.path.join("uploads", file.filename)
    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    name = os.path.splitext(file.filename)[0]
    return {"doc": name, "chunks": index_pdf(path, name)}

@app.post("/ask")
def ask(body: AskBody):
    return ask_pdf(body.question)

@app.post("/inspect")
async def inspect(file: UploadFile = File(...)):
    data = await file.read()
    result = inspect_image(data, file.content_type or "image/jpeg")
    result["report"] = write_report(result)
    result["ticket"] = draft_ticket(result)
    return result

@app.get("/tickets")
def get_tickets():
    return list_tickets()

@app.post("/tickets/{ticket_id}/approve")
def approve_ticket(ticket_id: int):
    set_status(ticket_id, "approved")
    return {"id": ticket_id, "status": "approved"}

@app.post("/tickets/{ticket_id}/reject")
def reject_ticket(ticket_id: int):
    set_status(ticket_id, "rejected")
    return {"id": ticket_id, "status": "rejected"}


from fastapi.staticfiles import StaticFiles

app.mount("/", StaticFiles(directory="static", html=True), name="static")    