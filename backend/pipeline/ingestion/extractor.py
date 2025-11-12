import pymupdf as fitz

from exceptions import IngestionError
from ingestion.validator import validate_file_type


def extract_text_from_pdf(file_path):
    if not validate_file_type(file_path):
        raise IngestionError("Invalid file type")
    doc = fitz.open(file_path)
    text = ""
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        text += page.get_text("text")
    return text
