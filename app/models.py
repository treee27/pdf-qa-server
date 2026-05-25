from sqlalchemy import Column, String, Text
from app.database import Base

class PDFDocument(Base):
    __tablename__ = "pdf_documents"

    id = Column(String, primary_key=True, index=True)
    filename = Column(String)
    content = Column(Text)