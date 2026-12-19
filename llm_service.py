from google import genai

from backend.config import GEMINI_API_KEY, GEMINI_MODEL


def generate_text(system_prompt: str, user_prompt: str) -> str:
    if not GEMINI_API_KEY:
        raise RuntimeError(
            "GEMINI_API_KEY is not configured. Add it to the .env file."
        )

    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.interactions.create(
        model=GEMINI_MODEL,
        system_instruction=system_prompt,
        input=user_prompt,
    )
    content = response.output_text
    if not content:
        raise RuntimeError("The language model returned an empty response.")
    return content.strip()
