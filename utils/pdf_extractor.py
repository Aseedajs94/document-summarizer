import fitz  # PyMuPDF
import pytesseract
from pdf2image import convert_from_path
import tempfile
import os

def extract_text_from_pdf(uploaded_file):
    full_text = ""
    fallback_to_ocr = False

    try:
        doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
        for page in doc:
            text = page.get_text()
            if not text.strip():
                fallback_to_ocr = True
                break
            full_text += text
    except Exception:
        fallback_to_ocr = True

    if fallback_to_ocr or not full_text.strip():
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.getbuffer())
            tmp_path = tmp.name

        images = convert_from_path(tmp_path, dpi=300)
        for img in images:
            full_text += pytesseract.image_to_string(img)

        os.remove(tmp_path)

    return full_text.strip()
