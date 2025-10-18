from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse

from ..database import files_col
from ..utils.auth import get_current_user_id
from ..services.pdf_export import build_pdf_report


router = APIRouter(prefix="/export", tags=["export"])


@router.get("/pdf/{file_id}")
def export_pdf(file_id: str, user_id: str = Depends(get_current_user_id)):
    doc = files_col.find_one({"_id": ObjectId(file_id), "user_id": user_id})
    if not doc:
        raise HTTPException(status_code=404, detail="File not found")

    sections = {
        "Filename": doc.get("filename", ""),
        "Extracted Content": doc.get("content_extracted", ""),
        "Summary": doc.get("summary", ""),
        "Keywords": ", ".join(doc.get("keywords", []) or []),
        "Sentiment": doc.get("sentiment", ""),
        "Transcription": doc.get("transcription", ""),
        "Image Caption": doc.get("image_caption", ""),
        "Gemini Response": doc.get("gemini_response", ""),
    }
    pdf_bytes = build_pdf_report("Processed Report", sections)
    return StreamingResponse(iter([pdf_bytes]), media_type="application/pdf", headers={
        "Content-Disposition": f"attachment; filename=report_{file_id}.pdf"
    })


