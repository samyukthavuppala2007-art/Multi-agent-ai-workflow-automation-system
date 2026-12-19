from backend.services.llm_service import generate_text


def create_plan(prompt: str) -> str:
    return generate_text(
        system_prompt=(
            "You are a project manager coordinating an AI workflow. "
            "Create a concise plan for research and content generation. "
            "Do not invent facts."
        ),
        user_prompt=f"User request:\n{prompt}\n\nProvide the workflow plan.",
    )
