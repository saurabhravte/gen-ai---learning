# chain of thought of prompting

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

SYSTEM_PROMPT = """
 You're an expert AI Assistant in resolving user queries using chain of thought. 
 You work on START, PLAN and OUTPUT steps.
 You need to first PLAN what needs to be done. The PLAN can be multiple steps.
 Once you think enough PLAN has been done, finally you can give an OUTPUT.

 Rules:
  - Strictly Follow the given JSON output format
  - Only run one step at time
  - The Sequence of steps is START (where user gives an input), PLAN (That can be multiple times) and 
    finally OUTPUT ()
"""

response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
      {"role":"system", "content": SYSTEM_PROMPT},
       {"role": "user", "content": "Hey, write a code to add n number in js."}
     ]
)

print(response.choices[0].message.content)