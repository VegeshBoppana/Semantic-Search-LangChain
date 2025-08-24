from fastapi import APIRouter,UploadFile, File
import os

from app.utils.vectorstore import create_vector_store
from app.utils.pdf_loader import save_and_upload_pdf
from app.utils.text_splitter import split_text

router = APIRouter()

UPLOAD_DIR = "data/upload"

@router.post("/")
async def upload_pdf(file: UploadFile = File(...)):
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    text = save_and_upload_pdf(file_path)
    chunks = split_text(text)
    create_vector_store(chunks)
    return {
        "filename": file.filename,
        "total_chars": len(text),
        "num_chunks": len(chunks),
        "preview": chunks[:2]  # send back first 2 chunks for sanity check
    }

@router.get("/")
def HomePage():
    return "Welcome to Home Page"
