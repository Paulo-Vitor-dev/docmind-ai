from app.schemas.document_analysis import DocumentAnalysis
from app.services.evaluation_service import evaluate_analysis


def test_perfect_document_analysis():

    expected = DocumentAnalysis(
        document_type="Contrato de Prestação de Serviços",
        title="Contrato nº 25/2026",
        summary="Contrato de desenvolvimento de software.",
        parties=[
            "Empresa Alpha Ltda.",
            "Empresa Beta Tecnologia Ltda."
        ],
        dates=[
            "10 de agosto de 2026",
            "10 de fevereiro de 2027"
        ],
        monetary_values=[
            "R$ 18.500,00"
        ],
        obligations=[
            "Entregar o sistema até o encerramento do contrato."
        ],
        risk_points=[
            "Multa de 10% em caso de atraso superior a 30 dias."
        ]
    )

    predicted = DocumentAnalysis(
        document_type="Contrato de Prestação de Serviços",
        title="Contrato nº 25/2026",
        summary="Contrato entre Alpha e Beta.",
        parties=[
            "Empresa Alpha Ltda.",
            "Empresa Beta Tecnologia Ltda."
        ],
        dates=[
            "10 de agosto de 2026",
            "10 de fevereiro de 2027"
        ],
        monetary_values=[
            "R$ 18.500,00"
        ],
        obligations=[],
        risk_points=[]
    )

    result = evaluate_analysis(
        expected,
        predicted
    )

    assert result.parties.score == 1.0
    assert result.dates.score == 1.0
    assert result.monetary_values.score == 1.0
    assert result.overall_score == 1.0

def test_partial_document_analysis():

    expected = DocumentAnalysis(
        document_type="Contrato",
        title=None,
        summary="Teste",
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
        ],
        obligations=[],
        risk_points=[]
    )

    predicted = DocumentAnalysis(
        document_type="Contrato",
        title=None,
        summary="Teste",
        parties=[
            "Empresa Alpha"
        ],
        dates=[
            "10/08/2026"
        ],
        monetary_values=[
            "R$ 18.500,00"
        ],
        obligations=[],
        risk_points=[]
    )

    result = evaluate_analysis(
        expected,
        predicted
    )

    assert result.parties.score == 0.5
    assert result.dates.score == 0.5
    assert result.monetary_values.score == 1.0
    assert result.overall_score == 0.67