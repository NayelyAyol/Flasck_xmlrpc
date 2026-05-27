FROM python:latest

WORKDIR /app

# Instalamos requests para que XML-RPC pueda mandar HTTP hacia el contenedor Flask
RUN pip install --no-cache-dir flask requests

COPY server.py .

EXPOSE 9000

CMD ["python", "server.py"]