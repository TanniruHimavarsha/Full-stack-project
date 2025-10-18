from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def build_pdf_report(title: str, sections: dict[str, str]) -> bytes:
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 50
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, title)
    y -= 30
    c.setFont("Helvetica", 10)

    for heading, content in sections.items():
        if y < 100:
            c.showPage()
            y = height - 50
            c.setFont("Helvetica", 10)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, y, heading)
        y -= 16
        c.setFont("Helvetica", 10)
        for line in (content or "").splitlines():
            if y < 60:
                c.showPage()
                y = height - 50
                c.setFont("Helvetica", 10)
            c.drawString(60, y, line[:100])
            y -= 14
        y -= 10

    c.showPage()
    c.save()
    pdf = buffer.getvalue()
    buffer.close()
    return pdf


