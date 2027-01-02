# chain of thought of prompting

import os

from dotenv import load_dotenv
from openai import OpenAI

import json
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
    finally OUTPUT (which is going to be displayed to the user)

    Output JSON Format:
    {"step" : "START" | "PLAN" | "OUTPUT", "content" : "string"}

    Example:
    START: Hey, Can you solve 2 + 3 * 5 / 10
    PLAN: {"step": "PLAN": "content": "Seems like the user is interested in math problem"}
    PLAN: {"step":"PLAN", "content" :"Yes, The BODMAS is correct thing to be done here"}
    PLAN: {"step":"PLAN", "content" :"First we must multiply 3 * 5 which is 15"}
    PLAN: {"step":"PLAN", "content" :"Now the new equation is 2 + 15 / 10"}
    PLAN: {"step":"PLAN", "content" :"we must perform divide that is 15/10 = 1.5"}
    PLAN: {"step":"PLAN", "content" :"now the new equation is 2 + 1.5"}
    PLAN: {"step":"PLAN", "content" :"now finally lets perform the add 3.5"}
    PLAN: {"step":"PLAN", "content" :"Great, we have solved and finally left with 3.5 as answer"}
    PLAN: {"step":"OUTPUT", "content" :"3.5"}
"""

response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    response_format={"type": "json_object"},
    messages=[
      {"role":"system", "content": SYSTEM_PROMPT},
      {"role": "user", "content": "Hey, write a code to add n number in js."},
      {"role": "assistant", "content": json.dumps({"step": "START", "content": "The user wants a JavaScript function to add an arbitrary number of numbers (n numbers)." })}
    ]
)

print(response.choices[0].message.content)