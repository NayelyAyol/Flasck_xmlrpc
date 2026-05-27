FROM python:latest

# Definimos la carpeta interna del contenedor
WORKDIR /app

# Instalamos las dependencias necesarias de Flask y Requests
RUN pip install --no-cache-dir flask requests

# Copiamos el archivo del servidor al contenedor
COPY servidor.py .

# Exponemos el puerto de Flask
EXPOSE 5000

# Comando para arrancar nuestra API REST
CMD ["python", "servidor.py"]