from functools import lru_cache
from app.utils.pdf_reader import read_pdf


@lru_cache(maxsize=1)
def get_resume_text(file_path: str) -> str:

    resume_text = read_pdf(file_path)

    if not resume_text.strip():
        raise ValueError("Resume contains no readable text.")

    return resume_text