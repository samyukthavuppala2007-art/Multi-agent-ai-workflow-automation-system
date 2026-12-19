from backend.agents.content_agent import write_content
from backend.agents.manager_agent import create_plan
from backend.agents.research_agent import conduct_research
from backend.agents.reviewer_agent import review_content
from backend.workflows.state import WorkflowState


def run_workflow(prompt: str) -> WorkflowState:
    """Run the manager, research, content, and review stages in order."""
    plan = create_plan(prompt)
    research = conduct_research(prompt, plan)
    draft = write_content(prompt, research)
    final_answer = review_content(prompt, draft, research)
    return {
        "prompt": prompt,
        "plan": plan,
        "research": research,
        "draft": draft,
        "final_answer": final_answer,
    }
