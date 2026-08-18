from app.services.ai_service import analyze_document_with_ai
from fastapi import APIRouter, File, HTTPException, UploadFile

from app.services.document_extractor import extract_text


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


ALLOWED_CONTENT_TYPES = {
    "application/pdf",
    "text/plain"
}

MAX_FILE_SIZE = 5 * 1024 * 1024


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=415,
            detail="Formato não suportado. Envie um arquivo PDF ou TXT."
        )

    content = await file.read()

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Arquivo muito grande. O limite é 5 MB."
        )

    try:
        extracted_text = extract_text(
            content=content,
            content_type=file.content_type
        )

    except UnicodeDecodeError:
        raise HTTPException(
            status_code=422,
            detail="Não foi possível interpretar o arquivo TXT."
        )

    except Exception:
        raise HTTPException(
            status_code=422,
            detail="Não foi possível extrair o conteúdo do documento."
        )

    if not extracted_text.strip():
        raise HTTPException(
            status_code=422,
            detail="Nenhum texto foi encontrado no documento."
        )

    return {
        "message": "Documento processado com sucesso!",
        "filename": file.filename,
        "content_type": file.content_type,
        "size_bytes": len(content),
        "characters": len(extracted_text),
        "text": extracted_text
    }

@router.post("/analyze")
async def analyze_document(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=415,
            detail="Formato não suportado. Envie um arquivo PDF ou TXT."
        )

    content = await file.read()

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Arquivo muito grande. O limite é 5 MB."
        )

    try:
        extracted_text = extract_text(
            content=content,
            content_type=file.content_type
        )

    except UnicodeDecodeError:
        raise HTTPException(
            status_code=422,
            detail="Não foi possível interpretar o arquivo TXT."
        )

    except Exception:
        raise HTTPException(
            status_code=422,
            detail="Não foi possível extrair o conteúdo do documento."
        )

    if not extracted_text.strip():
        raise HTTPException(
            status_code=422,
            detail="Nenhum texto foi encontrado no documento."
        )

    try:
        analysis = analyze_document_with_ai(
            extracted_text
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Erro durante a análise com IA: {str(error)}"
        )

    return {
        "message": "Documento analisado com sucesso!",
        "filename": file.filename,
        "analysis": analysis
    }