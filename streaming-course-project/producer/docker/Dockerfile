FROM python:3.10-slim

WORKDIR /app

COPY producer /app/producer

RUN pip install --no-cache-dir pydantic kafka-python

CMD ["python", "producer/kafka_producer.py"]
