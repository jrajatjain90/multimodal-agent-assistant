# Multimodal Agent Assistant

A multi-agent assistant built on Databricks. It answers questions from uploaded PDFs, inspects product images for defects, writes a defect report, and drafts a ticket that a person approves before it is saved.

## Architecture

```mermaid
flowchart LR
    U[User] --> W[Web page]
    W --> API[FastAPI backend]
    API --> P[PDF agent<br/>chunk, embed, retrieve, answer]
    P --> V[(Chroma vector store)]
    P --> L[Llama 4 Maverick<br/>Databricks]
    API --> I[Image agent<br/>vision inspection]
    I --> L
    I --> R[Report agent]
    R --> A[Action agent<br/>drafts ticket]
    A --> T[(Ticket store)]
    A --> H{Human approval}
    H --> T
```


## Portal

**Ask a PDF**

![Ask a PDF](docs/PDF_Asks.png)

**Inspect an image, with report and ticket approval**

![Inspect an image](docs/inspect.png)

## Agents


- **PDF agent:** splits an uploaded PDF into chunks, embeds them with BGE Large EN, finds the closest chunks to a question, and answers from them with page citations.
- **Image agent:** sends a product photo to the vision model and returns a structured result with defect type, location, severity and confidence.
- **Report agent:** turns an inspection result into a short, formatted defect report, using only the facts in the result.
- **Action agent:** drafts a ticket for any defect and saves it as pending. Nothing is approved until a person clicks Approve or Reject.

## Tech stack

Databricks (Llama 4 Maverick, BGE Large EN), Python, FastAPI, ChromaDB, SQLite, PyMuPDF, HTML/CSS/JavaScript

## API endpoints

| Method | Path | Purpose |
|--------|------|---------|
| POST | /upload-pdf | Upload and index a PDF |
| POST | /ask | Ask a question about the indexed PDF |
| POST | /inspect | Inspect an image, write a report and draft a ticket |
| GET | /tickets | List tickets |
| POST | /tickets/{id}/approve | Approve a ticket |
| POST | /tickets/{id}/reject | Reject a ticket |

## Run locally

1. Create a `.env` file:

```
DATABRICKS_HOST=
DATABRICKS_TOKEN=
```

2. Install and start:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install openai python-dotenv chromadb pymupdf fastapi uvicorn python-multipart
python -m uvicorn main:app --reload
```

3. Open `http://127.0.0.1:8000/`.