from typing import Optional


def extract_text_from_pdf(path: str) -> str:
    try:
        import fitz  # PyMuPDF
    except Exception:
        return ""
    text = []
    with fitz.open(path) as doc:
        for page in doc:
            text.append(page.get_text())
    return "\n".join(text).strip()


def extract_text_from_pdfminer(path: str) -> str:
    try:
        from pdfminer.high_level import extract_text
    except Exception:
        return ""
    try:
        return extract_text(path) or ""
    except Exception:
        return ""


def extract_text_from_docx(path: str) -> str:
    try:
        import docx
    except Exception:
        return ""
    try:
        document = docx.Document(path)
        return "\n".join(p.text for p in document.paragraphs).strip()
    except Exception:
        return ""


def extract_text_from_pptx(path: str) -> str:
    try:
        from pptx import Presentation
    except Exception:
        return ""
    try:
        prs = Presentation(path)
        texts = []
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    texts.append(shape.text)
        return "\n".join(texts).strip()
    except Exception:
        return ""


def extract_text_from_plain(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read().strip()
    except Exception:
        return ""


def extract_text_auto(path: str, ext: str) -> str:
    e = ext.lower()
    if e == "pdf":
        text = extract_text_from_pdf(path)
        if not text:
            text = extract_text_from_pdfminer(path)
        return text
    if e == "docx":
        return extract_text_from_docx(path)
    if e == "pptx":
        return extract_text_from_pptx(path)
    if e in {"txt", "md"}:
        return extract_text_from_plain(path)
    return ""


