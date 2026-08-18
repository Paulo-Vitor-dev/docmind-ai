from typing import Optional

from pydantic import BaseModel, Field


class DocumentAnalysis(BaseModel):
    document_type: str = Field(
        description="Tipo do documento analisado"
    )

    title: Optional[str] = Field(
        default=None,
        description="Título ou identificação do documento"
    )

    summary: str = Field(
        description="Resumo objetivo do conteúdo"
    )

    parties: list[str] = Field(
        default_factory=list,
        description="Pessoas, empresas ou entidades relevantes"
    )

    dates: list[str] = Field(
        default_factory=list,
        description="Datas relevantes encontradas"
    )

    monetary_values: list[str] = Field(
        default_factory=list,
        description="Valores monetários encontrados"
    )

    obligations: list[str] = Field(
        default_factory=list,
        description="Principais obrigações identificadas"
    )

    risk_points: list[str] = Field(
        default_factory=list,
        description="Possíveis pontos de atenção"
    )