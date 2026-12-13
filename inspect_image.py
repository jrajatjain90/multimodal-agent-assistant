import base64
import json
from llm import client, CHAT_MODEL

PROMPT = """You are a quality inspection agent. Look at this product image.
Return ONLY valid JSON with keys:
defect_found (true or false),
defect_type (scratch, dent, crack, stain, missing_part, discoloration, other, or none),
location (short description of where, using only what is clearly visible; do not guess which side, orientation or position unless it is obvious, or none),
severity (low, medium, high, or none),
confidence (low, medium or high),
summary (one sentence)."""

def to_data_url(image_bytes: bytes, mime: str = "image/jpeg") -> str:
    return f"data:{mime};base64,{base64.b64encode(image_bytes).decode()}"

def inspect_image(image_bytes: bytes, mime: str = "image/jpeg") -> dict:
    r = client.chat.completions.create(
        model=CHAT_MODEL,
        temperature=0,
        max_tokens=500,
        messages=[{
            "role": "user",
            "content": [
                {"type": "text", "text": PROMPT},
                {"type": "image_url", "image_url": {"url": to_data_url(image_bytes, mime)}},
            ],
        }],
    )
    txt = r.choices[0].message.content.strip()
    txt = txt.replace("```json", "").replace("```", "").strip()
    return json.loads(txt)