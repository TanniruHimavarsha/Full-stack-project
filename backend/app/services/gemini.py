import requests
from typing import List, Optional
from ..config import load_settings


settings = load_settings()


def _gemini_request(prompt: str) -> str:
    if not settings.gemini_api_key or not settings.gemini_api_url:
        return ""
    headers = {"Content-Type": "application/json"}
    params = {"key": settings.gemini_api_key}
    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }
    try:
        resp = requests.post(settings.gemini_api_url, headers=headers, params=params, json=payload, timeout=60)
        resp.raise_for_status()
        data = resp.json()
        # Gemini v1beta style response
        candidates = data.get("candidates", [])
        if candidates:
            parts = candidates[0].get("content", {}).get("parts", [])
            if parts:
                return parts[0].get("text", "")
        return ""
    except Exception:
        return ""


def summarize_text(text: str) -> str:
    prompt = f"Summarize the following content concisely:\n\n{text[:8000]}"
    return _gemini_request(prompt)


def extract_keywords(text: str) -> List[str]:
    prompt = (
        "Extract 5-10 key keywords from the following content. Return a comma-separated list only.\n\n"
        + text[:8000]
    )
    result = _gemini_request(prompt)
    keywords = [k.strip() for k in result.split(",") if k.strip()]
    return keywords


def analyze_sentiment(text: str) -> str:
    prompt = (
        "Classify the overall sentiment of the following text as Positive, Neutral, or Negative, "
        "and explain briefly in one sentence.\n\n" + text[:8000]
    )
    return _gemini_request(prompt)


def answer_query(context: str, question: str) -> str:
    prompt = (
        "You are given the following context. Answer the question based only on the context.\n\n"
        f"Context:\n{context[:10000]}\n\nQuestion: {question}\nAnswer:"
    )
    return _gemini_request(prompt)


