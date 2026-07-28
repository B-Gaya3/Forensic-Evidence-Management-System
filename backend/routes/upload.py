from fastapi import APIRouter, UploadFile, File
import os
import shutil

from services.metadata import extract_metadata

router = APIRouter()

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload")
async def upload_evidence(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    metadata = extract_metadata(file_path)

    return {
        "message": "Evidence uploaded successfully",
        "filename": file.filename,
        "metadata": metadata,
    }