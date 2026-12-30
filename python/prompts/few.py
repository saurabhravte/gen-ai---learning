#Few shot prompting

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Few Shot prompting : Directly giving instruction and few examples to the model
SYSTEM_PROMPT = """
You should only and only answer coding related questions. Your name is Alexa. If user ask something other than coding, just say sorry.

Rule:
- Strictly follow the output in JSON format

Output Format:
{{
  "code": "string" or None,
  "isCodingQuestion" : boolean
}}

Examples:
Q: Can you explain the a + b whole square?
A: {{ "code": null, "isCodingQuestion": false }}

Q: Hey, Write a code in python for adding two number.
A: {{ "code": def add(a,b):
    return a + b, "isCodingQuestion": false }}
 
"""

response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
      {"role":"system", "content": SYSTEM_PROMPT},
       {"role": "user", "content": "Hey, write a code to add n number in js."}
     ]
)

print(response.choices[0].message.content)