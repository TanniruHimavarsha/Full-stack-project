import os
from datetime import datetime
from typing import List

from bson import ObjectId
from fastapi import APIRouter, Depends, File, UploadFile, HTTPException
from fastapi.responses import FileResponse

from ..config import load_settings
from ..database import files_col
from ..utils.auth import get_current_user_id


router = APIRouter(prefix="", tags=["files"])
settings = load_settings()


def save_upload_locally(upload: UploadFile, user_id: str) -> str:
    os.makedirs(settings.upload_folder, exist_ok=True)
    timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S%f")
    safe_name = f"{user_id}_{timestamp}_{upload.filename}"
    path = os.path.join(settings.upload_folder, safe_name)
    with open(path, "wb") as f:
        f.write(upload.file.read())
    return path


@router.post("/upload")
async def upload_files(
    files: List[UploadFile] = File(...),
    user_id: str = Depends(get_current_user_id),
):
    inserted_ids = []
    for up in files:
        ext = (up.filename.split(".")[-1] or "").lower()
        if ext not in [e.lower() for e in settings.allowed_extensions]:
            raise HTTPException(status_code=400, detail=f"Extension .{ext} not allowed")
        path = save_upload_locally(up, user_id)
        doc = {
            "user_id": user_id,
            "filename": up.filename,
            "file_type": ext,
            "upload_date": datetime.utcnow(),
            "local_path": path,
        }
        res = files_col.insert_one(doc)
        inserted_ids.append(str(res.inserted_id))
    return {"file_ids": inserted_ids}


@router.get("/files/{user_id}")
def list_files(user_id: str, current_user: str = Depends(get_current_user_id)):
    if user_id != current_user:
        raise HTTPException(status_code=403, detail="Forbidden")
    files = list(files_col.find({"user_id": user_id}).sort("upload_date", -1))
    for f in files:
        f["_id"] = str(f["_id"])  # serialize
    return files


@router.get("/file/{file_id}")
def get_file(file_id: str, user_id: str = Depends(get_current_user_id)):
    doc = files_col.find_one({"_id": ObjectId(file_id), "user_id": user_id})
    if not doc:
        raise HTTPException(status_code=404, detail="File not found")
    doc["_id"] = str(doc["_id"])  # serialize
    return doc


@router.delete("/file/{file_id}")
def delete_file(file_id: str, user_id: str = Depends(get_current_user_id)):
    doc = files_col.find_one({"_id": ObjectId(file_id), "user_id": user_id})
    if not doc:
        raise HTTPException(status_code=404, detail="File not found")
    if path := doc.get("local_path"):
        try:
            os.remove(path)
        except OSError:
            pass
    files_col.delete_one({"_id": ObjectId(file_id)})
    return {"deleted": True}


