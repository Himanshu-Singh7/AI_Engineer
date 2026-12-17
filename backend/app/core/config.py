
import os
from dotenv import load_dotenv

load_dotenv()

MY_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_MODEL = "openai/gpt-oss-120b"


class GroqError(Exception):
    pass


if not MY_API_KEY:
    raise GroqError("API key is not present")
