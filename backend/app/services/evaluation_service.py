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

    # Precision
    if found_count == 0:
        precision = 1.0 if expected_count == 0 else 0.0
    else:
        precision = correct_count / found_count

    # Recall
    if expected_count == 0:
        recall = 1.0 if found_count == 0 else 0.0
    else:
        recall = correct_count / expected_count

    # F1-Score
    if precision + recall == 0:
        f1_score = 0.0
    else:
        f1_score = (
            2 * precision * recall
            / (precision + recall)
        )

    return FieldMetric(
        expected=expected_count,
        found=found_count,
        correct=correct_count,
        precision=round(precision, 2),
        recall=round(recall, 2),
        f1_score=round(f1_score, 2)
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

    metrics = [
        parties_metric,
        dates_metric,
        monetary_metric
    ]

    overall_precision = sum(
        metric.precision for metric in metrics
    ) / len(metrics)

    overall_recall = sum(
        metric.recall for metric in metrics
    ) / len(metrics)

    overall_f1_score = sum(
        metric.f1_score for metric in metrics
    ) / len(metrics)

    return EvaluationResult(
        parties=parties_metric,
        dates=dates_metric,
        monetary_values=monetary_metric,
        overall_precision=round(overall_precision, 2),
        overall_recall=round(overall_recall, 2),
        overall_f1_score=round(overall_f1_score, 2)
    )