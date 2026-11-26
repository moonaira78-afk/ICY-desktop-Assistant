import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
key = os.getenv("GROQ_API_KEY")
print("Key starts with:", key[:4] if key else "NOT FOUND")

client = OpenAI(api_key=key, base_url="https://api.groq.com/openai/v1")
for m in client.models.list().data:
    print(m.id)