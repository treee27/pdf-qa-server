# PDF Q&A Server

AI-powered PDF Question Answering backend built using FastAPI, HuggingFace Transformers, and PyTorch.  
Upload PDFs, ask questions from documents, and get intelligent answers in real time using NLP-based inference.

---

# Features

- Upload PDF documents
- Extract text using PyMuPDF
- Ask questions from uploaded PDFs
- AI-powered question answering using FLAN-T5
- REST API support
- Real-time WebSocket communication
- SQLite database integration
- Rate limiting using SlowAPI
- Local offline inference support
- Swagger API documentation
- Multi-turn contextual chat support
- Pytest testing support

---

# Tech Stack

| Technology | Purpose |
|---|---|
| FastAPI | Backend framework |
| HuggingFace Transformers | NLP inference |
| FLAN-T5 | Question answering model |
| PyTorch | Deep learning backend |
| PyMuPDF | PDF text extraction |
| SQLite | Metadata storage |
| WebSockets | Real-time communication |
| SlowAPI | Rate limiting |
| Pytest | API testing |

---

# Project Structure

```txt
pdf-qa-server/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── pdf_utils.py
│   ├── qa_engine.py
│   ├── websocket_manager.py
│   ├── rate_limiter.py
│   └── config.py
│
├── uploads/
│
├── tests/
│   └── test_api.py
│
├── requirements.txt
├── README.md
├── .gitignore
└── pdfqa.db
```

---

# Installation

## 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPO_URL
cd pdf-qa-server
```

---

# 2. Create Virtual Environment

## Windows

```bash
python -m venv venv
venv\Scripts\activate
```

## Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Requirements

Create `requirements.txt`

```txt
fastapi
uvicorn
python-multipart
sqlalchemy
pydantic
pymupdf
transformers
torch
websockets
slowapi
pytest
httpx
sentencepiece
```

---

# Running the Server

```bash
uvicorn app.main:app --reload
```

Server starts at:

```txt
http://127.0.0.1:8000
```

Swagger API Docs:

```txt
http://127.0.0.1:8000/docs
```

---

# API Endpoints

## Home Endpoint

### GET /

Returns server status.

### Response

```json
{
  "message": "PDF QA Server Running"
}
```

---

# Upload PDF

## POST /upload

Upload a PDF file.

### Request

Form Data:

```txt
file: sample.pdf
```

### Response

```json
{
  "file_id": "uuid-generated-id",
  "filename": "sample.pdf"
}
```

---

# Ask Questions

## POST /ask/{file_id}

Ask questions from uploaded PDFs.

### Example

```txt
POST /ask/1234-5678?question=What is machine learning?
```

### Response

```json
{
  "question": "What is machine learning?",
  "answer": "Machine learning is a subset of AI..."
}
```

---

# WebSocket Support

## Endpoint

```txt
ws://127.0.0.1:8000/ws/{file_id}
```

Supports real-time contextual conversations with uploaded PDFs.

---

# Example WebSocket Client

```python
import asyncio
import websockets

async def chat():
    uri = "ws://127.0.0.1:8000/ws/YOUR_FILE_ID"

    async with websockets.connect(uri) as websocket:

        while True:
            question = input("You: ")

            await websocket.send(question)

            answer = await websocket.recv()

            print("Bot:", answer)

asyncio.run(chat())
```

---

# Database

SQLite is used for storing:

- PDF metadata
- Extracted text content
- File identifiers

Database file:

```txt
pdfqa.db
```

---

# AI Model

Current model:

```txt
google/flan-t5-base
```

Used through HuggingFace Transformers for local inference.

---

# Testing

Run tests using:

```bash
pytest
```

---

# Example Test

```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")

    assert response.status_code == 200
```

---

# Rate Limiting

Implemented using SlowAPI.

Current limit:

```txt
5 requests/minute
```

Prevents API abuse.

---

# Future Improvements

- RAG Architecture
- FAISS Vector Search
- JWT Authentication
- Docker Support
- PostgreSQL Integration
- Redis Caching
- React Frontend
- Streaming LLM Responses
- Semantic Search
- Multi-user Sessions
- LangChain Integration

---

# Performance Notes

- First startup downloads HuggingFace model
- Model size may exceed 1GB
- Subsequent runs use cached model
- Large PDFs may increase inference latency

---

# Important Notes

DO NOT upload:

- `venv/`
- `uploads/`
- `.db`
- HuggingFace model cache

Your `.gitignore` should exclude them.

---

# Example .gitignore

```gitignore
venv/
__pycache__/
uploads/
*.db
.env
.cache/
.pytest_cache/
```

---

# Resume Description

Built a FastAPI + WebSocket backend for real-time PDF Q&A using HuggingFace Transformers and PyTorch; extracted text via PyMuPDF with contextual multi-turn sessions.

Persisted PDF metadata in SQLite, enforced rate limiting on REST and WebSocket endpoints, and validated the NLP pipeline with Pytest across edge cases.

---

# License

MIT License

---

# Author

Darshan Salunke