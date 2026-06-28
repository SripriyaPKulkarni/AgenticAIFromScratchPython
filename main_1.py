# This is a sample Python script.
from langchain.chat_models import init_chat_model
import os

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

model = init_chat_model(model="gemini-3-flash-preview",model_provider="google-genai",api_key=GOOGLE_API_KEY)

with open('IPL.txt') as file:
    best=file.read()
response = model.invoke((f"Which of the IPL team has best Fan base with best players: {best}"))
print(response.content[0]['text'])



