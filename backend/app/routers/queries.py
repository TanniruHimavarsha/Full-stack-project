from datetime import datetime
from typing import List
from fastapi import APIRouter, Depends

from ..database import queries_col, files_col
from ..utils.auth import get_current_user_id
from ..services.gemini import answer_query


router = APIRouter(prefix="", tags=["queries"])


@router.post("/query")
def ask_query(question: str, user_id: str = Depends(get_current_user_id)):
    # Build context from user's files' extracted content and summaries (simple concat)
    docs = list(files_col.find({"user_id": user_id}, {"content_extracted": 1, "summary": 1}).limit(10))
    context = "\n\n".join([(d.get("summary") or "") + "\n" + (d.get("content_extracted") or "") for d in docs])
    response = answer_query(context, question)
    queries_col.insert_one({
        "user_id": user_id,
        "query_text": question,
        "response_text": response,
        "timestamp": datetime.utcnow(),
    })
    return {"response": response}


@router.get("/queries/{user_id}")
def get_queries(user_id: str, current_user: str = Depends(get_current_user_id)):
    assert user_id == current_user
    items = list(queries_col.find({"user_id": user_id}).sort("timestamp", -1))
    for it in items:
        it["_id"] = str(it["_id"])  # serialize
    return items


