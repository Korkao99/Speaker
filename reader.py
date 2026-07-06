import PyPDF2
import re
import unicodedata
from docx import Document

def read_pdf(file_path):
    text = ""
    try:
        with open(file_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() or ""
    except (PyPDF2.errors.PdfReadError, OSError) as err:
        print(f"Skipping unreadable PDF: {file_path} ({err})")
        return ""

    if not text.strip():
        try:
            import pdfplumber 

            with pdfplumber.open(file_path) as pdf:
                text = "\n".join([(page.extract_text() or "") for page in pdf.pages])
        except Exception:
            pass

    return text

def read_word(file_path):
    doc = Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])

def check_keywords(text, keywords):
    normalized_text = unicodedata.normalize("NFC", text)
    normalized_text = re.sub(r"\s+", "", normalized_text)
    found = []
    for word in keywords:
        normalized_word = re.sub(r"\s+", "", unicodedata.normalize("NFC", word))
        if normalized_word and normalized_word in normalized_text:
            found.append(word)
    return found