from app.utils.pdf_reader import read_pdf

extract_text_from_pdf = read_pdf("data/resume/Himanshu_Singh_Backend_GenAI_Resume.pdf")
print(extract_text_from_pdf)