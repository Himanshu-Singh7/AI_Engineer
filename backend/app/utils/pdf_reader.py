from pypdf import PdfReader

def read_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    extract_text = ""
    for page in reader.pages:
        extract_text += page.extract_text() + ""
        return extract_text