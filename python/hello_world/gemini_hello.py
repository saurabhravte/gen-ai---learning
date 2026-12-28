from dotenv import load_dotenv
from google import genai

client = genai.Client(
  api_key=GEMINI_API_KEY
)

response = client.models.generate_content(
  model="gemini-3.5-flash-lite",
  contents="Explain how ai works in a few words."
)

print(response.text)