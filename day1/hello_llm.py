
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


# Custom Exception
class GroqError(Exception):
    pass
# Load environment variables
load_dotenv()

# Get API key
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise GroqError("API key is not found")

# Create Groq client
client = Groq(api_key=my_api_key)

# Model
model = "openai/gpt-oss-120b"

# User prompt
role = "user"
prompt = "Do you know Virat Kohali"

# Create messages
message = {
    "role": role,
    "content": prompt
}

messages = [message]

# Call LLM
response = client.chat.completions.create(
    model=model,
    messages=messages
)
# Print response
##print(response.usage)
print('############################')
answer = response.choices[0].message.content
print(answer)