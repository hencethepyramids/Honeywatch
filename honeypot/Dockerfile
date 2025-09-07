FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY log_forwarder.py .

CMD ["python", "log_forwarder.py"]
