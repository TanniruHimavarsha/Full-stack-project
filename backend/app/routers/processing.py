from datetime import datetime
from bson import ObjectId
from fastapi import APIRouter, HTTPException, Depends

from ..database import files_col
from ..utils.auth import get_current_user_id
from ..services.text_extractor import extract_text_auto
from ..services.image_extractor import image_to_text
from ..services.av_transcriber import transcribe_audio_video
from ..services.gemini import summarize_text, extract_keywords, analyze_sentiment


router = APIRouter(prefix="", tags=["processing"])


def _get_file_owned(file_id: str, user_id: str):
    doc = files_col.find_one({"_id": ObjectId(file_id), "user_id": user_id})
    if not doc:
        raise HTTPException(status_code=404, detail="File not found")
    return doc


@router.post("/process/{file_id}")
def process_file(file_id: str, user_id: str = Depends(get_current_user_id)):
    doc = _get_file_owned(file_id, user_id)
    path = doc.get("local_path")
    ext = (doc.get("file_type") or "").lower()

    extracted = ""
    if ext in {"pdf", "docx", "pptx", "txt", "md"}:
        extracted = extract_text_auto(path, ext)
    elif ext in {"png", "jpg", "jpeg"}:
        extracted = image_to_text(path)
    elif ext in {"mp3", "mp4", "wav", "m4a"}:
        extracted = transcribe_audio_video(path)

    files_col.update_one(
        {"_id": ObjectId(file_id)},
        {"$set": {"content_extracted": extracted}},
    )
    return {"content_extracted": bool(extracted)}


@router.post("/summarize/{file_id}")
def summarize(file_id: str, user_id: str = Depends(get_current_user_id)):
    doc = _get_file_owned(file_id, user_id)
    text = doc.get("content_extracted") or ""
    summary = summarize_text(text)
    files_col.update_one({"_id": ObjectId(file_id)}, {"$set": {"summary": summary}})
    return {"summary": summary}


@router.post("/keywords/{file_id}")
def keywords(file_id: str, user_id: str = Depends(get_current_user_id)):
    doc = _get_file_owned(file_id, user_id)
    text = doc.get("content_extracted") or ""
    kws = extract_keywords(text)
    files_col.update_one({"_id": ObjectId(file_id)}, {"$set": {"keywords": kws}})
    return {"keywords": kws}


@router.post("/analyze/{file_id}")
def analyze(file_id: str, user_id: str = Depends(get_current_user_id)):
    doc = _get_file_owned(file_id, user_id)
    text = doc.get("content_extracted") or ""
    sent = analyze_sentiment(text)
    files_col.update_one({"_id": ObjectId(file_id)}, {"$set": {"sentiment": sent}})
    return {"sentiment": sent}


