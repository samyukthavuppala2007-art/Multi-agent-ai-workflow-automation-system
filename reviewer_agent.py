from backend.services.llm_service import generate_text


def review_content(prompt: str, draft: str, research: str) -> str:
    return generate_text(
        system_prompt=(
            "You are a strict editor. Check relevance, clarity, and whether the "
            "draft is supported by the research. Return the corrected final "
            "answer only; preserve useful details and do not add unsupported facts."
        ),
        user_prompt=(
            f"User request:\n{prompt}\n\nResearch notes:\n{research}\n\n"
            f"Draft to review:\n{draft}"
        ),
    )
