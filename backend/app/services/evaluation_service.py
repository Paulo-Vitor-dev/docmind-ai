from app.schemas.document_analysis import DocumentAnalysis
from app.schemas.evaluation import EvaluationResult, FieldMetric
import re
import unicodedata
from difflib import SequenceMatcher


def normalize_text(value: str) -> str:
    value = value.lower().strip()

    # Remove acentos
    value = unicodedata.normalize("NFD", value)
    value = "".join(
        char
        for char in value
        if unicodedata.category(char) != "Mn"
    )

    # Remove pontuação
    value = re.sub(r"[^\w\s]", "", value)

    # Remove espaços duplicados
    value = re.sub(r"\s+", " ", value)

    return value.strip()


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
    obligations_metric = calculate_semantic_field_metric(
        expected.obligations,
        predicted.obligations
    )

    risk_points_metric = calculate_semantic_field_metric(
        expected.risk_points,
        predicted.risk_points
    )

    metrics = [
        parties_metric,
        dates_metric,
        monetary_metric,
        obligations_metric,
        risk_points_metric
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
    obligations=obligations_metric,
    risk_points=risk_points_metric,
    overall_precision=round(overall_precision, 2),
    overall_recall=round(overall_recall, 2),
    overall_f1_score=round(overall_f1_score, 2),
    )

def calculate_semantic_field_metric(
    expected_values: list[str],
    predicted_values: list[str],
    threshold: float = 0.75
) -> FieldMetric:

    expected_count = len(expected_values)
    found_count = len(predicted_values)

    matched_predicted = set()
    correct_count = 0

    for expected_value in expected_values:

        best_match_index = None
        best_similarity = 0.0

        for index, predicted_value in enumerate(predicted_values):

            if index in matched_predicted:
                continue

            similarity = calculate_similarity(
                expected_value,
                predicted_value
            )

            if similarity > best_similarity:
                best_similarity = similarity
                best_match_index = index

        if (
            best_match_index is not None
            and best_similarity >= threshold
        ):
            correct_count += 1
            matched_predicted.add(best_match_index)

    if found_count == 0:
        precision = 1.0 if expected_count == 0 else 0.0
    else:
        precision = correct_count / found_count

    if expected_count == 0:
        recall = 1.0 if found_count == 0 else 0.0
    else:
        recall = correct_count / expected_count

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
        f1_score=round(f1_score, 2),
    )

def calculate_similarity(
    first_value: str,
    second_value: str
) -> float:

    first_normalized = normalize_text(first_value)
    second_normalized = normalize_text(second_value)

    return SequenceMatcher(
        None,
        first_normalized,
        second_normalized
    ).ratio()