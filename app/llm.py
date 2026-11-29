import asyncio
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ServerError
from app.schemas import OfertaLaboral

load_dotenv()
client = genai.Client()

async def estructurar_oferta(texto_web: str, max_reintentos: int = 3) -> OfertaLaboral:
    for intento in range(1, max_reintentos + 1):
        try:
            response = await client.aio.models.generate_content(
                model="gemini-3.8-flash",
                contents=f"Extrae la información clave de esta oferta laboral:\n\n{texto_web}",
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=OfertaLaboral,
                    temperature=0.1,
                ),
            )
            return OfertaLaboral.model_validate_json(response.text)
        except ServerError:
            if intento == max_reintentos:
                raise
            # Espera progresiva (2s, luego 4s) sin congelar el servidor
            await asyncio.sleep(intento * 2)