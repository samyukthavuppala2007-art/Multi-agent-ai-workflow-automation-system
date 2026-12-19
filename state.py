from typing import TypedDict


class WorkflowState(TypedDict):
    prompt: str
    plan: str
    research: str
    draft: str
    final_answer: str
