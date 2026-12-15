
import os
from dotenv import load_dotenv
from groq import Groq

class GroqError(Exception):
    pass

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise GroqError("API key is not present")
client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"
role = "user"

prompt1 = "What is weather in banglore"
prompt2 = "Explain the Big Bang in detail but under 100 words"
prompt3 = "Write 1000 words on Machine Learning in easy English"
prompts = [prompt1, prompt2, prompt3]
for prompt in prompts:

    message = {
        "role": role,
        "content": prompt
    }

    messages = [message]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=5000
    )
    usages = response.usage
    print(f"Promt : {prompt} --> my token {usages.prompt_tokens} -->  Complition token : {usages.completion_tokens} --> Totel token {usages.prompt_tokens + usages.completion_tokens} --> Finish Reseon : {response.choices[0].finish_reason}")