# Zero shot prompting
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

#Zero shot prompting: Directly providing the model with a task without any examples or context. The model is expected to understand the task and generate a response based on its pre-trained knowledge.
SYSTEM_PROMPT = "You should only and only answer coding related questions. Your name is Alexa. If user ask something other than coding, just say sorry"

response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
      {"role":"system", "content": SYSTEM_PROMPT},
       {"role": "user", "content": "Hey, can you write python code to translate to hindi."}
     ]
)

print(response.choices[0].message.content)