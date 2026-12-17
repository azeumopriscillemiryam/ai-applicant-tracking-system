
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader
from docx import Document


def extract_text(file_data, filename):

    extension = Path(filename).suffix.lower()

    if len(file_data) > 5 * 1024 * 1024:
        raise ValueError("Maximum file size: 5 MB.")

    if extension == ".pdf":

        reader = PdfReader(BytesIO(file_data))

        if len(reader.pages) > 30:
            raise ValueError("Maximum PDF length: 30 pages.")

        text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    elif extension == ".docx":

        document = Document(BytesIO(file_data))

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
        ]

        # Extract content from Word tables
        for table in document.tables:

            for row in table.rows:

                paragraphs.extend(
                    cell.text for cell in row.cells
                )

        text = "\n".join(paragraphs)

    elif extension == ".txt":

        text = file_data.decode(
            "utf-8",
            errors="replace"
        )

    else:

        raise ValueError(
            "Supported formats: PDF, DOCX and TXT."
        )

    if not text.strip():

        raise ValueError(
            "No text found. Scanned PDFs may require OCR."
        )

    return text.strip()
