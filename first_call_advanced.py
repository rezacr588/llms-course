import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel(
    "gemini-2.5-flash-lite",
    generation_config=genai.GenerationConfig(
        temperature=0.7,
        max_output_tokens=150,
    ),
    system_instruction="You are a helpful assistant."
)

response = model.generate_content("Explain what an API is in simple terms.")

print(response.text)
print(f"\nTokens used: {response.usage_metadata.total_token_count}")