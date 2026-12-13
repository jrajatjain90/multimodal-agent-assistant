import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DATABRICKS_TOKEN"),
    base_url=f"https://{os.getenv('DATABRICKS_HOST')}/ai-gateway/mlflow/v1",
)

CHAT_MODEL = "system.ai.llama-4-maverick"
EMBED_MODEL = "system.ai.bge-large-en"

def embed(texts: list[str]) -> list[list[float]]:
    r = client.embeddings.create(model=EMBED_MODEL, input=texts)
    return [d.embedding for d in r.data]

def chat(messages: list[dict], max_tokens: int = 800) -> str:
    r = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=messages,
        temperature=0,
        max_tokens=max_tokens,
    )
    return r.choices[0].message.content.strip()