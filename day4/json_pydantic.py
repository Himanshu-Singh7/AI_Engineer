import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field
import json

class GroqError(Exception):
    pass

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise GroqError("Api key is not found")

client = Groq(api_key= my_api_key)
model = "openai/gpt-oss-120b"

class Ticket(BaseModel):
    name:str
    email:str
    contant:str = Field(validation_alias="phone")
    issue:str

schema = Ticket.model_json_schema()

response_formate = {
    "type" : "json_object"
}

system_promt = f"""
Extract the personal information from the ticket.Follow this JSON schema strictly:{schema} Return valid JSON
"""

message_system = {
    'role' : 'system',
    'content': system_promt
}

text = "Hello my name is Himanshu. Yesterday broke my girlfraild Khushi.i have a iphone which is not working  at all. My address is delhi.My email is abc@gmail.com.My contant number is +919310664280"
promt = f"""
This is a customer ticket. Please extract the personal information from this. {text}
"""

role = 'user'
message = {
    'role': role,
    'content' : promt
}

messages = [message_system,message]

response = client.chat.completions.create(model= model , messages= messages ,response_format=response_formate)
answer = response.choices[0].message.content

## How to raed

raw_json = answer
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.contant)
print(ticket.issue)






