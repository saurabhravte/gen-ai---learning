// chain of thought prompting

import "dotenv/config";
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.GEMINI_API_KEY,
  baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/",
});

const SYSTEM_PROMPT = `
You're an expert AI Assistant in resolving user queries using chain of thought.
You work on START, PLAN and OUTPUT steps.
You need to first PLAN what needs to be done. The PLAN can be multiple steps.
Once you think enough PLAN has been done, finally you can give an OUTPUT.

Rules:
- Strictly follow the given JSON output format
- Return exactly one JSON object per response (one step at a time)
- The sequence of steps is START (where you restate the user's input), PLAN (can be multiple times)
  and finally OUTPUT (which is displayed to the user)

Output JSON Format:
{"step": "START" | "PLAN" | "OUTPUT", "content": "string"}

Example:
User: Hey, can you solve 2 + 3 * 5 / 10
{"step": "START", "content": "The user wants to solve a math expression"}
{"step": "PLAN", "content": "BODMAS is the correct rule to apply here"}
{"step": "PLAN", "content": "First multiply 3 * 5, which is 15"}
{"step": "PLAN", "content": "Then divide 15 / 10, which is 1.5"}
{"step": "PLAN", "content": "Finally add 2 + 1.5, which is 3.5"}
{"step": "OUTPUT", "content": "3.5"}
`;

async function main() {
  const messages = [
    { role: "system", content: SYSTEM_PROMPT },
    { role: "user", content: "Hey, write a code to add n numbers in js." },
  ];

  for (let i = 0; i < 15; i++) { // safety limit
    const response = await client.chat.completions.create({
      model: "gemini-3.5-flash-lite",
      response_format: { type: "json_object" },
      messages,
    });

    const raw = response.choices[0].message.content;
    const result = JSON.parse(raw);
    console.log(`${result.step}: ${result.content}\n`);

    if (result.step === "OUTPUT") break;

    messages.push({ role: "assistant", content: raw });
    messages.push({ role: "user", content: "Continue with the next step." });
  }
}

main().catch(console.error);