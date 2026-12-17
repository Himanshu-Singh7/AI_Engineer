from app.ai.llm import generate_response
from app.services.resume_service import get_resume_text

RESUME_PATH = "data/resume/Himanshu_Singh_Backend_GenAI_Resume.pdf"

def chat_with_recruiter(question: str) -> str:
    resume_context = get_resume_text(RESUME_PATH)
    response = generate_response(prompt=question,resume_context=resume_context)
    return response