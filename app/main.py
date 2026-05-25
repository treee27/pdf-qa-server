from fastapi import FastAPI, UploadFile, File, WebSocket
from app.pdf_utils import extract_text_from_pdf
from app.qa_engine import answer_question
from app.database import SessionLocal, engine
from app.models import Base, PDFDocument
from app.websocket_manager import manager
import shutil
import uuid
from app.rate_limiter import limiter
from slowapi.middleware import SlowAPIMiddleware
from fastapi import Request


app = FastAPI()
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "PDF QA Server Running"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    file_path = f"uploads/{file_id}.pdf"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = extract_text_from_pdf(file_path)

    db = SessionLocal()

    pdf_doc = PDFDocument(
        id=file_id,
        filename=file.filename,
        content=extracted_text
    )

    db.add(pdf_doc)
    db.commit()

    return {
        "file_id": file_id,
        "filename": file.filename
    }

@app.post("/ask/{file_id}")
async def ask_question(file_id: str, question: str):
    db = SessionLocal()

    pdf = db.query(PDFDocument).filter(
        PDFDocument.id == file_id
    ).first()

    if not pdf:
        return {"error": "PDF not found"}

    answer = answer_question(question, pdf.content)

    return {
        "question": question,
        "answer": answer
    }
@app.post("/ask/{file_id}")
@limiter.limit("5/minute")
async def ask_question(
    request: Request,
    file_id: str,
    question: str
):

    db = SessionLocal()

    pdf = db.query(PDFDocument).filter(
        PDFDocument.id == file_id
    ).first()

    if not pdf:
        return {"error": "PDF not found"}

    answer = answer_question(
        question,
        pdf.content
    )

    return {
        "question": question,
        "answer": answer
    }

@app.websocket("/ws/{file_id}")
async def websocket_chat(websocket: WebSocket, file_id: str):
    await manager.connect(websocket)

    db = SessionLocal()

    pdf = db.query(PDFDocument).filter(
        PDFDocument.id == file_id
    ).first()

    if not pdf:
        await websocket.send_text("PDF not found")
        return

    try:
        while True:
            question = await websocket.receive_text()

            answer = answer_question(
                question,
                pdf.content
            )

            await websocket.send_text(answer)

    except:
        manager.disconnect(websocket)