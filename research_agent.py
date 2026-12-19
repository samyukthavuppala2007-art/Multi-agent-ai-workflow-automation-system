from backend.services.llm_service import generate_text


def conduct_research(prompt: str, plan: str) -> str:
    return generate_text(
        system_prompt=(
            "You are a careful research assistant. Provide relevant background "
            "and distinguish established information from uncertainty. You do "
            "not have live web access; never claim that you verified current facts."
        ),
        user_prompt=(
            f"User request:\n{prompt}\n\nCoordinator's plan:\n{plan}\n\n"
            "Provide concise research notes useful for answering the request."
        ),
    )
