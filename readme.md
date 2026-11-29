# AI Web Extractor API

Microservicio REST asíncrono para la extracción y estructuración automática de ofertas laborales desde sitios web dinámicos, utilizando **FastAPI**, **Playwright**, **Pydantic** y **Google Gemini**.

## Arquitectura del Pipeline

```text
[Cliente] ──POST /extract──▶ [FastAPI + Pydantic] ──▶ [Playwright (Chromium Headless)]
                                                                   │
[Cliente] ◀──JSON Validado── [FastAPI] ◀── [Gemini + Retry/Backoff] ◀── Texto limpio
```

* **Resiliencia ante cambios de diseño:** Al combinar extracción de texto visible con *Structured Outputs* (`response_schema`), el extractor no depende de selectores CSS frágiles.
* **Manejo de fallos de terceros:** Implementa reintentos asíncronos con *backoff* progresivo (`asyncio.sleep`) ante saturación (`503 UNAVAILABLE`) y traduce excepciones a códigos HTTP semánticos (`200`, `422`, `503`, `500`).
* **Gestión segura de recursos:** Cierre garantizado de instancias de Chromium (`try/finally`) para evitar fugas de memoria.

## Stack Tecnológico

* **Backend:** Python 3.12, FastAPI, Uvicorn, Pydantic
* **Scraping Asíncrono:** Playwright (Chromium Headless)
* **IA / Extracción Estructurada:** Google GenAI SDK (`gemini-3.8-flash`)
* **Infraestructura:** Docker, Docker Compose

## Estructura del Proyecto

```text
ai-web-extractor/
├── app/
│   ├── __init__.py
│   ├── main.py          # Endpoints REST (/health, /extract) y manejo de errores HTTP
│   ├── schemas.py       # Contratos de entrada/salida con Pydantic
│   ├── scraper.py       # Motor de navegación asíncrona con Playwright
│   └── llm.py           # Cliente asíncrono de Gemini con reintentos
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

## Ejecución Rápida con Docker

1. Clona el repositorio y entra a la carpeta:
   ```bash
   git clone [https://github.com/99junior/ai-web-extractor.git](https://github.com/99junior/ai-web-extractor.git)
   cd ai-web-extractor
   ```

2. Crea tu archivo `.env` a partir de la plantilla y agrega tu API Key de Google AI Studio:
   ```bash
   cp .env.example .env
   ```

3. Construye y levanta el contenedor:
   ```bash
   docker compose up --build
   ```

4. Abre la documentación interactiva (Swagger UI) en `http://127.0.0.1:8000/docs`.

## Ejemplo de Uso

**Request (`POST /extract`):**
```json
{
  "url": "[https://realpython.github.io/fake-jobs/jobs/senior-python-developer-0.html](https://realpython.github.io/fake-jobs/jobs/senior-python-developer-0.html)"
}
```

**Response (`200 OK`):**
```json
{
  "titulo_puesto": "Senior Python Developer",
  "empresa": "Payne, Roberts and Davis",
  "modalidad": "Presencial",
  "tecnologias": ["Python"],
  "anos_experiencia_minimos": 0
}
```

## Roadmap (v2 — En desarrollo)

* Persistencia y caché de URLs en **PostgreSQL** + endpoint de analítica de habilidades demandadas.
* Procesamiento en lote asíncrono (`POST /jobs/batch`) mediante **Redis + Worker**.
* Motor de compatibilidad (`POST /match`) entre perfiles/CV y ofertas almacenadas.
* Suite de pruebas unitarias con **pytest** (mocks) e integración continua en **GitHub Actions**.