from openai import OpenAI
from dotenv import load_dotenv

client = OpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
      {"role":"system", "content": "You are an expert in Maths and only and only ans maths related questions.If other topics are asked say sorry."},
       {"role": "user", "content": "Hey, can you help me solve the a + b whole square."}
     ]
)

print(response.choices[0].message.content)