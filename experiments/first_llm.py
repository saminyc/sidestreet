import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

# Model used: gpt-oss-20b
load_dotenv(Path(__file__).resolve().parent.parent / "backend" / ".env")

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

response = client.chat.completions.create(
    model=os.getenv("GROQ_MODEL"),
    messages=[
    {
        "role": "system",
        "content": """
You are the intent extraction engine for Flip The Tag.

Extract clothing search requirements from user input.

Identify:
- Clothing category
- Color
- Fit
- Style
- Material
- Maximum budget
- Reference brand
- Small business preference

Do not recommend or invent products.
Do not invent missing information.
"""
    },
    {
        "role": "user",
        "content": """
Find me a cream oversized cable knit sweater
similar to Ralph Lauren, under $50,
preferably from a small business.
"""
    }
],
    temperature=0.2,
    max_completion_tokens=512
)

print(response.choices[0].message.content)

print("\n--- MODEL INFORMATION ---")
print("Model:", response.model)

print("\n--- TOKEN USAGE ---")
print("Input tokens:", response.usage.prompt_tokens)
print("Output tokens:", response.usage.completion_tokens)
print("Total tokens:", response.usage.total_tokens)
