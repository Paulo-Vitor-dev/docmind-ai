from pydantic import BaseModel


class FieldMetric(BaseModel):
    expected: int
    found: int
    correct: int

    precision: float
    recall: float
    f1_score: float


class EvaluationResult(BaseModel):
    parties: FieldMetric
    dates: FieldMetric
    monetary_values: FieldMetric
    obligations: FieldMetric
    risk_points: FieldMetric

    overall_precision: float
    overall_recall: float
    overall_f1_score: float