import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

class GrokError(Exception):
    pass

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise GrokError("Api key is not Found")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

role = "user"
promt = "Suggest some creative and catchy names for my new online food delivery startup."

message_system = {
    "role": "system",
    "content": 'You are my Brand Manager Suggest some online food dilivery application name for my new startup'
}
message = {
    'role':role,
    "content": 'You are an experienced Brand Manager and Branding Expert.Suggest only one name.'
}

messages = [message_system,message]
##Temperature default is Zero is mening safe
response = client.chat.completions.create(model=model , messages= messages,temperature=1)
print(response.choices[0].message.content)