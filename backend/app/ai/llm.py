
from groq import Groq
from app.core.config import MY_API_KEY, GROQ_MODEL
from app.ai.prompts import SYSTEM_PROMPT

client = Groq(api_key=MY_API_KEY)


def generate_response(prompt: str, resume_context: str) -> str:

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": f"""
Candidate Resume:
{resume_context}

Recruiter's Question:
{prompt}
"""
            }
        ],
        temperature=0.2,
        max_tokens=500
    )

    return response.choices[0].message.content
