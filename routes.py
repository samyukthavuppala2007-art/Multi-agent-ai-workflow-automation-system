import logging

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.workflows.graph import run_workflow

logger = logging.getLogger(__name__)
router = APIRouter()


class WorkflowRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=10_000)


class WorkflowResponse(BaseModel):
    prompt: str
    plan: str
    research: str
    draft: str
    final_answer: str


@router.post("/workflow", response_model=WorkflowResponse)
def create_workflow(request: WorkflowRequest) -> WorkflowResponse:
    prompt = request.prompt.strip()
    if not prompt:
        raise HTTPException(status_code=422, detail="Prompt must not be empty.")

    try:
        return WorkflowResponse(**run_workflow(prompt))
    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    except Exception as error:
        logger.exception("Workflow execution failed")
        raise HTTPException(
            status_code=502, detail="Workflow execution failed"
        ) from error
