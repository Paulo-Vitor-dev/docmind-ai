from fastapi import APIRouter

from app.schemas.evaluation import EvaluationResult
from app.schemas.evaluation_request import EvaluationRequest
from app.services.evaluation_service import evaluate_analysis


router = APIRouter(
    prefix="/evaluation",
    tags=["Evaluation"]
)


@router.post(
    "/compare",
    response_model=EvaluationResult
)
def compare_analysis(
    data: EvaluationRequest
):
    return evaluate_analysis(
        expected=data.expected,
        predicted=data.predicted
    )