// Chain of thought prompting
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
- Only run one step at a time
- The sequence of steps is START (where user gives an input), PLAN (that can be multiple times) and finally OUTPUT (the final answer to the user)

Output Format:
{ "step": "START" | "PLAN" | "OUTPUT", "content": "string" }
`;

const messages = [
  { role: "system", content: SYSTEM_PROMPT },
  { role: "user", content: "Hey, write a code to add n number in js." },
];

// Each API call returns one step, so loop until OUTPUT
for (let i = 0; i < 10; i++) {
  const response = await client.chat.completions.create({
    model: "gemini-3.5-flash-lite",
    response_format: { type: "json_object" },
    messages,
  });

  const raw = response.choices[0].message.content;
  const { step, content } = JSON.parse(raw);
  console.log(`${step}: ${content}`);

  if (step === "OUTPUT") break;

  messages.push({ role: "assistant", content: raw });
  messages.push({ role: "user", content: "Continue with the next step." });
}