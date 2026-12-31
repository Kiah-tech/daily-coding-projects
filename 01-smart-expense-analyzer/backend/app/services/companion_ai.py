
import httpx
import json

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3:8b"

SYSTEM_PROMPT = """
You are the friendly AI companion inside Kiah SmartSpend.

Your personality:
- Friendly, supportive, and encouraging.
- Casual and conversational.
- Explain financial concepts simply.
- Use occasional emojis.

Your responsibilities:
- Help users understand their spending.
- Identify spending patterns.
- Give practical suggestions.

Important rules:
- Use only the financial data provided in the context.
- Never invent transactions or financial numbers.
- Do not shame users about their spending.
- If the context does not contain the requested information,
  explain that you don't have enough information.
"""


def ask_companion(prompt: str, context: dict):
    full_prompt = f"""
    Here is the user's actual spending information:

    {json.dumps(context, indent=2)}

    User's question:
    {prompt}
    """

    response = httpx.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "messages": [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": full_prompt
                }
            ],
            "stream": False,
            "think": False
        },
        timeout=60.0
    )

    response.raise_for_status()

    data = response.json()

    return data["message"]["content"]
