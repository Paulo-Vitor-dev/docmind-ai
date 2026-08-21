from pydantic import BaseModel

from app.schemas.document_analysis import DocumentAnalysis


class EvaluationRequest(BaseModel):
    expected: DocumentAnalysis
    predicted: DocumentAnalysis