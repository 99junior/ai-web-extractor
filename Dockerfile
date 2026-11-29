FROM python:3.12-slim

WORKDIR /app

# 1. Copiamos e instalamos dependencias primero para aprovechar la caché de capas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 2. Instalamos libatomic1 (requerida por el driver Node de Playwright), luego Chromium y limpiamos caché de apt
RUN apt-get update && apt-get install -y --no-install-recommends libatomic1 \
    && playwright install --with-deps chromium \
    && rm -rf /var/lib/apt/lists/*

# 3. Copiamos el código fuente de nuestra API
COPY app/ ./app/

EXPOSE 8000

# 4. Levantamos Uvicorn escuchando en todas las interfaces de red del contenedor
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]