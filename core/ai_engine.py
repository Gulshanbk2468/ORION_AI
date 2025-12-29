from google import genai
from config.api_keys import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def ask_orion(prompt: str) -> str:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text.strip()
