import os
import pdfplumber
from docx import Document


def extract_text_from_pdf(file_path: str) -> str:
    text_chunks = []

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_chunks.append(page_text)

    return "\n".join(text_chunks)


def extract_text_from_docx(file_path: str) -> str:
    doc = Document(file_path)

    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]

    table_text = []
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    table_text.append(cell.text)

    return "\n".join(paragraphs + table_text)


def extract_resume_text(file_path: str) -> str:
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"No such file: {file_path}")

    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return extract_text_from_pdf(file_path)
    elif ext == ".docx":
        return extract_text_from_docx(file_path)
    else:
        raise ValueError(
            f"Unsupported file type '{ext}'. Only .pdf and .docx are supported."
        )


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python3 extractor.py <path_to_resume>")
    else:
        result = extract_resume_text(sys.argv[1])
        print(result[:1000])