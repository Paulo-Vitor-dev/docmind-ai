from app.schemas.document_analysis import DocumentAnalysis
from app.services.evaluation_service import evaluate_analysis


def create_analysis(
    parties=None,
    dates=None,
    monetary_values=None
):
    return DocumentAnalysis(
        document_type="Contrato",
        title="Contrato de Teste",
        summary="Documento utilizado para testes.",
        parties=parties or [],
        dates=dates or [],
        monetary_values=monetary_values or [],
        obligations=[],
        risk_points=[]
    )


def test_perfect_document_analysis():

    expected = create_analysis(
        parties=[
            "Empresa Alpha",
            "Empresa Beta"
        ],
        dates=[
            "10/08/2026",
            "10/02/2027"
        ],
        monetary_values=[
            "R$ 18.500,00"
        ]
    )

    predicted = create_analysis(
        parties=[
            "Empresa Alpha",
            "Empresa Beta"
        ],
        dates=[
            "10/08/2026",
            "10/02/2027"
        ],
        monetary_values=[
            "R$ 18.500,00"
        ]
    )

    result = evaluate_analysis(
        expected,
        predicted
    )

    assert result.overall_precision == 1.0
    assert result.overall_recall == 1.0
    assert result.overall_f1_score == 1.0

def test_analysis_with_false_positive():

    expected = create_analysis(
        monetary_values=[
            "R$ 18.500,00"
        ]
    )

    predicted = create_analysis(
        monetary_values=[
            "R$ 18.500,00",
            "Multa de 10%"
        ]
    )

    result = evaluate_analysis(
        expected,
        predicted
    )

    assert result.monetary_values.correct == 1
    assert result.monetary_values.found == 2

    assert result.monetary_values.precision == 0.5
    assert result.monetary_values.recall == 1.0
    assert result.monetary_values.f1_score == 0.67

def test_analysis_with_missing_value():

    expected = create_analysis(
        parties=[
            "Empresa Alpha",
            "Empresa Beta"
        ]
    )

    predicted = create_analysis(
        parties=[
            "Empresa Alpha"
        ]
    )

    result = evaluate_analysis(
        expected,
        predicted
    )

    assert result.parties.correct == 1
    assert result.parties.expected == 2

    assert result.parties.precision == 1.0
    assert result.parties.recall == 0.5
    assert result.parties.f1_score == 0.67