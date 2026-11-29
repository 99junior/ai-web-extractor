from fastapi import FastAPI, HTTPException
from google.genai.errors import ServerError
from app.schemas import ExtractionRequest, OfertaLaboral
from app.scraper import extraer_texto_web
from app.llm import estructurar_oferta

app = FastAPI(
    title="AI Web Extractor API",
    description="Microservicio de extracción web con Playwright y estructuración con Gemini.",
    version="1.0.0",
)

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/extract", response_model=OfertaLaboral)
async def extract_job_data(payload: ExtractionRequest):
    try:
        texto_crudo = await extraer_texto_web(str(payload.url))

        if not texto_crudo.strip():
            raise HTTPException(status_code=422, detail="No se encontró texto visible en la página.")

        datos_estructurados = await estructurar_oferta(texto_crudo)
        return datos_estructurados

    except HTTPException:
        raise
    except ServerError:
        raise HTTPException(
            status_code=503,
            detail="El proveedor de IA (Gemini) está temporalmente saturado. Intenta nuevamente en unos segundos."
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en el pipeline de extracción: {str(e)}")