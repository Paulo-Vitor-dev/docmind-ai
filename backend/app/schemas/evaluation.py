from pydantic import BaseModel


class FieldMetric(BaseModel):
    expected: int
    found: int
    correct: int
    score: float


class EvaluationResult(BaseModel):
    parties: FieldMetric
    dates: FieldMetric
    monetary_values: FieldMetric
    overall_score: float