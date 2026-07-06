from fastapi import APIRouter, HTTPException

from app.schemas import TextRequest, TextResponse, ActionType, AllTasksResponse
from app.llm_service import process_text, process_all

router = APIRouter(prefix="/api/v1", tags=["Text Processing"])


def _handle_request(action: ActionType, payload: TextRequest) -> TextResponse:
    try:
        result = process_text(action.value, payload.text)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Error processing text: {exc}")
    return TextResponse(action=action, original_text=payload.text, result=result)


@router.post("/summarize", response_model=TextResponse)
def summarize(payload: TextRequest):
    """Summarize the text"""
    return _handle_request(ActionType.summarize, payload)


@router.post("/rewrite", response_model=TextResponse)
def rewrite(payload: TextRequest):
    """Rewrite the text with a better tone"""
    return _handle_request(ActionType.rewrite, payload)


@router.post("/grammar-correction", response_model=TextResponse)
def grammar_correction(payload: TextRequest):
    """Correct grammar and spelling"""
    return _handle_request(ActionType.grammar_correction, payload)


@router.post("/process-all", response_model=AllTasksResponse)
def process_all_tasks(payload: TextRequest):
    """Run all three tasks in parallel using RunnableParallel"""
    try:
        results = process_all(payload.text)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Error processing text: {exc}")
    return AllTasksResponse(original_text=payload.text, **results)
