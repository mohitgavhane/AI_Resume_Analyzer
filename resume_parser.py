from pypdf import PdfReader
from docx import Document


def extract_text(file):
    """
    Extract text from PDF or DOCX files.
    """

    if file.name.endswith(".pdf"):
        reader = PdfReader(file)
        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    elif file.name.endswith(".docx"):
        doc = Document(file)
        text = ""

        for para in doc.paragraphs:
            text += para.text + "\n"

        return text

    else:
        return "Unsupported file format."