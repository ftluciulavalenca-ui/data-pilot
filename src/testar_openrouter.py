import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

resposta = client.chat.completions.create(
    model=os.getenv("OPENROUTER_MODEL"),
    messages=[{"role": "user", "content": "Diga olá em português, em uma frase."}],
)

print(resposta.choices[0].message.content)