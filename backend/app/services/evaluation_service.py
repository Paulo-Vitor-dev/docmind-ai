from app.schemas.document_analysis import DocumentAnalysis
from app.schemas.evaluation import EvaluationResult, FieldMetric


def normalize_text(value: str) -> str:
    return value.strip().lower()


def calculate_field_metric(
    expected_values: list[str],
    predicted_values: list[str]
) -> FieldMetric:

    expected_normalized = {
        normalize_text(value)
        for value in expected_values
    }

    predicted_normalized = {
        normalize_text(value)
        for value in predicted_values
    }

    correct_values = (
        expected_normalized & predicted_normalized
    )

    expected_count = len(expected_normalized)
    found_count = len(predicted_normalized)
    correct_count = len(correct_values)

    if expected_count == 0:
        score = 1.0 if found_count == 0 else 0.0
    else:
        score = correct_count / expected_count

    return FieldMetric(
        expected=expected_count,
        found=found_count,
        correct=correct_count,
        score=round(score, 2)
    )


def evaluate_analysis(
    expected: DocumentAnalysis,
    predicted: DocumentAnalysis
) -> EvaluationResult:

    parties_metric = calculate_field_metric(
        expected.parties,
        predicted.parties
    )

    dates_metric = calculate_field_metric(
        expected.dates,
        predicted.dates
    )

    monetary_metric = calculate_field_metric(
        expected.monetary_values,
        predicted.monetary_values
    )

    overall_score = (
        parties_metric.score
        + dates_metric.score
        + monetary_metric.score
    ) / 3

    return EvaluationResult(
        parties=parties_metric,
        dates=dates_metric,
        monetary_values=monetary_metric,
        overall_score=round(overall_score, 2)
    )