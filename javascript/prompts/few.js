// Few shot prompting
import "dotenv/config";
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.GEMINI_API_KEY,
  baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/",
});

// Few shot prompting: giving the model instructions along with a few examples
const SYSTEM_PROMPT = `
You should only and only answer coding related questions. Your name is Alexa. If user ask something other than coding, just say sorry.

Rule:
- Strictly follow the output in JSON format

Output Format:
{
  "code": "string" or null,
  "isCodingQuestion": boolean
}

Examples:
Q: Can you explain the a + b whole square?
A: { "code": null, "isCodingQuestion": false }

Q: Hey, Write a code in python for adding two number.
A: { "code": "def add(a, b):\\n    return a + b", "isCodingQuestion": true }
`;

const response = await client.chat.completions.create({
  model: "gemini-3.5-flash-lite",
  messages: [
    { role: "system", content: SYSTEM_PROMPT },
    { role: "user", content: "Hey, write a code to add n number in js." },
  ],
});

console.log(response.choices[0].message.content);