# Usamos una imagen ligera de Python
FROM python:3.9-slim

# Definimos la carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copiamos los requisitos y los instalamos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el resto del código
COPY . .

# Comando para iniciar la aplicación
CMD ["python", "app.py"]