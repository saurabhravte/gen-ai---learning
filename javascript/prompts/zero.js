// Zero shot prompting
import "dotenv/config";
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.GEMINI_API_KEY,
  baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/",
});

// Zero shot prompting: Directly providing the model with a task without any examples.
// The model is expected to understand the task and respond using its pre-trained knowledge.
const SYSTEM_PROMPT =
  "You should only and only answer coding related questions. Your name is Alexa. If user ask something other than coding, just say sorry";

const response = await client.chat.completions.create({
  model: "gemini-3.5-flash-lite",
  messages: [
    { role: "system", content: SYSTEM_PROMPT },
    { role: "user", content: "Hey, can you write python code to translate to hindi." },
  ],
});

console.log(response.choices[0].message.content);