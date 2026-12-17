from app.services.chat_service import chat_with_recruiter

question = "What are the candidate's technical skills?"

response = chat_with_recruiter(question)

print("\nRECRUITER QUESTION:")
print(question)

print("\nAI RESPONSE:")
print(response)