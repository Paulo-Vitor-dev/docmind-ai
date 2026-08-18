from fastapi import FastAPI

from app.routers.documents import router as documents_router


app = FastAPI(
    title="DocMind AI API",
    description="API para processamento e análise inteligente de documentos.",
    version="1.0.0",
)


app.include_router(documents_router)


@app.get("/")
def root():
    return {
        "message": "DocMind AI API está funcionando!"
    }