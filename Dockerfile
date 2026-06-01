# 1. Imagen base oficial de Python ligera
FROM python:3.11-slim

# 2. Evitar que Python escriba archivos .pyc y asegurar logs inmediatos
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Directorio de trabajo dentro del contenedor (Raíz del proyecto)
WORKDIR /narrative-api

# 4. Instalar dependencias del sistema necesarias para compilar librerías de Postgres (psycopg2, etc.)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 5. Copiar requerimientos desde la raíz local a la raíz del contenedor e instalar
COPY requirements.txt .
RUN pip install --no-cache-dir \
    --trusted-host pypi.org \
    --trusted-host pypi.pythonorg \
    --trusted-host files.pythonhosted.org \
    -r requirements.txt

# 6. Copiar TODO el código del proyecto manteniendo tu estructura de carpetas
COPY . .

# 7. Exponer el puerto estándar de tu API
EXPOSE 8000

# 8. Comando de arranque adaptado a tu estructura modular
# Al estar 'main.py' dentro de la carpeta 'app/', Uvicorn debe llamarse como 'app.main:app'
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]