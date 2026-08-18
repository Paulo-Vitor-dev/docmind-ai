from io import BytesIO

from pypdf import PdfReader


def extract_text_from_txt(content: bytes) -> str:
    return content.decode("utf-8")


def extract_text_from_pdf(content: bytes) -> str:
    pdf_file = BytesIO(content)
    reader = PdfReader(pdf_file)

    pages_text = []

    for page in reader.pages:
        text = page.extract_text()

        if text:
            pages_text.append(text)

    return "\n".join(pages_text)


def extract_text(content: bytes, content_type: str) -> str:
    if content_type == "text/plain":
        return extract_text_from_txt(content)

    if content_type == "application/pdf":
        return extract_text_from_pdf(content)

    raise ValueError("Tipo de documento não suportado.")