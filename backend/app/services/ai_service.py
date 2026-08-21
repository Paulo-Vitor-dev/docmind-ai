import json
import os

from dotenv import load_dotenv
from google import genai

from app.schemas.document_analysis import DocumentAnalysis


load_dotenv()


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")


if not GEMINI_API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY não foi encontrada no arquivo .env."
    )


if not GEMINI_MODEL:
    raise RuntimeError(
        "GEMINI_MODEL não foi encontrado no arquivo .env."
    )


client = genai.Client(
    api_key=GEMINI_API_KEY
)


def build_analysis_prompt(document_text: str) -> str:
    return f"""
Você é um sistema especializado em análise estruturada
de documentos legais, normativos e administrativos.

Analise somente o conteúdo fornecido.

Não invente informações.

Extraia as informações abaixo:

- tipo do documento
- título ou identificação
- resumo
- pessoas, empresas ou entidades relevantes
- datas
- valores monetários expressos explicitamente em moeda

Regras importantes:

- "monetary_values" deve conter somente valores expressos
  em moeda, como R$ 10.000,00, US$ 500 ou € 1.000.

- Percentuais, multas percentuais, taxas e índices não devem
  ser classificados como valores monetários.

- Uma expressão como "multa de 10%" deve ser classificada
  como obrigação ou ponto de atenção, e não como
  monetary_values.

- Não deduza valores monetários que não estejam
  explicitamente escritos no documento.
- obrigações
- possíveis pontos de atenção

Caso uma informação não esteja presente, utilize
uma lista vazia ou valor nulo quando apropriado.

Retorne SOMENTE JSON válido no seguinte formato:

{{
  "document_type": "tipo do documento",
  "title": "título ou identificação",
  "summary": "resumo objetivo",
  "parties": [],
  "dates": [],
  "monetary_values": [],
  "obligations": [],
  "risk_points": []
}}

DOCUMENTO:

{document_text}
"""


def analyze_document_with_ai(
    document_text: str
) -> DocumentAnalysis:

    prompt = build_analysis_prompt(document_text)

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    raw_result = response.text

    parsed_result = json.loads(raw_result)

    return DocumentAnalysis.model_validate(
        parsed_result
    )