import os
import shutil
from pathlib import Path

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException,
    Depends
)

from sqlalchemy.orm import Session

from database import get_db
from models import UploadedFile
from config import (
    UPLOAD_FOLDER,
    SUPPORTED_FILES,
    MAX_UPLOAD_SIZE
)

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)

# Create upload folder if it doesn't exist
Path(UPLOAD_FOLDER).mkdir(
    parents=True,
    exist_ok=True
)


@router.post("/")
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Upload a document and save
    its metadata into the database.
    """

    # -------------------------------
    # Check extension
    # -------------------------------

    extension = os.path.splitext(
        file.filename
    )[1].lower()

    if extension not in SUPPORTED_FILES:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type."
        )

    # -------------------------------
    # Read file
    # -------------------------------

    contents = await file.read()

    if len(contents) > MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=400,
            detail="File exceeds maximum size."
        )

    save_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    # Save file
    with open(save_path, "wb") as buffer:
        buffer.write(contents)

    # -------------------------------
    # Store in Database
    # -------------------------------

    uploaded = UploadedFile(
        filename=file.filename,
        file_type=extension.replace(".", "")
    )

    db.add(uploaded)
    db.commit()
    db.refresh(uploaded)

    return {
        "message": "File uploaded successfully",
        "id": uploaded.id,
        "filename": uploaded.filename,
        "file_type": uploaded.file_type
    }