from backend.services.llm_service import generate_text


def write_content(prompt: str, research: str) -> str:
    return generate_text(
        system_prompt=(
            "You are a content specialist. Answer the user's request clearly, "
            "using the supplied research and avoiding unsupported claims."
        ),
        user_prompt=(
            f"User request:\n{prompt}\n\nResearch notes:\n{research}\n\n"
            "Draft the requested content."
        ),
    )
