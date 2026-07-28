FROM python:latest

WORKDIR /app

COPY bibliotecas.txt .

RUN pip install --no-cache-dir -r bibliotecas.txt

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]