import os
import httpx
from dotenv import load_dotenv

load_dotenv()

async def generate_summary(prompt: str) -> str:
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise RuntimeError("DEEPSEEK_API_KEY is missing from .env")

    url = "https://api.deepseek.com/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model":"deepseek-flash",
         "messages": [
             {
                 "role":"user", 
                 "content":prompt
              }
         ]
    }

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(url, headers=headers, json=payload)
            response.raise_for_status()
    except httpx.TimeoutException as exc:
        raise RuntimeError("DeepSeek request timed out") from exc
    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"DeepSeek returned HTTP {exc.response.status_code}"
        ) from exc
    except httpx.RequestError as exc:
        raise RuntimeError("Could not connect to DeepSeek") from exc

    data = response.json()
    return data["choices"][0]["message"]["content"]
